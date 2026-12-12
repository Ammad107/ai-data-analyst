"""Agentic Analytics V8 â€” offline regression evaluation (no Gemini calls).
Run from project root: python evaluate_agent.py
Optional: python evaluate_agent.py --csv path/to/agentic_analytics_test_sales.csv
"""
import argparse
import hashlib
import json
import math
import time
from pathlib import Path

import pandas as pd
from app import local_analysis, evidence_report, parse_saved_evidence, followup_context, financial_summary

ROOT = Path(__file__).resolve().parent
RESULTS = []


def check(name, fn):
    start = time.perf_counter()
    try:
        fn()
        status, detail = 'PASS', ''
    except Exception as exc:
        status, detail = 'FAIL', f'{type(exc).__name__}: {exc}'
    row = {'test': name, 'status': status, 'detail': detail,
           'elapsed_ms': round((time.perf_counter()-start)*1000, 2)}
    RESULTS.append(row)
    print(f'[{status}] {name}' + (f' â€” {detail}' if detail else ''), flush=True)


def expect(actual, expected):
    if isinstance(expected, (float, int)) and not isinstance(expected, bool):
        assert isinstance(actual, (int, float)) and math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-8), (actual, expected)
    else:
        assert actual == expected, (actual, expected)


def evidence(result, tool):
    return next(e['result'] for e in result['evidence'] if e['tool'] == tool)


def compare(result):
    return evidence(result, 'compare_difference')


def reject(fn):
    try:
        fn()
    except ValueError:
        return
    raise AssertionError('Expected ValueError')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', type=Path, help='Optional original synthetic sales CSV')
    args = parser.parse_args()
    RESULTS.clear()
    sample = pd.DataFrame({'product':['Laptop','Phone','Tablet','Laptop','Phone'],
                           'revenue':[5000,3000,2000,4500,3500],
                           'cost':[3200,1800,1200,3000,2100]})
    result = local_analysis(sample, 'revenue','cost','product',None)
    def totals():
        t = compare(result)['complete_row_totals']
        for k, v in {'revenue':18000,'cost':11300,'difference':6700,'margin_pct':6700/18000*100}.items():
            expect(t[k],v)
    check('Sample: revenue, cost, profit and weighted margin',totals)
    def groups():
        rows={r['group']:r for r in compare(result)['rows']}
        for k, v in {'Laptop':3300,'Phone':2600,'Tablet':800}.items(): expect(rows[k]['difference'],v)
        expect(compare(result)['groups'],3)
    check('Sample: grouped profit',groups)
    check('Sample: zero model calls reported',lambda: expect(result['calls'],0))
    def quality():
        df=pd.concat([sample,sample.iloc[[0]]],ignore_index=True)
        df.loc[1,'cost']=None
        d=evidence(local_analysis(df,'revenue','cost','product',None),'inspect_data')
        expect(d['rows'],6); expect(d['duplicate_rows'],1)
        expect(next(c['missing'] for c in d['columns'] if c['name']=='cost'),1)
    check('Data profile: missing values and duplicates',quality)
    def missing():
        df=pd.DataFrame({'g':['a','a','b',None],'revenue':[10,20,30,40],'cost':[4,None,15,10]})
        d=compare(local_analysis(df,'revenue','cost','g',None))
        expect(d['excluded_rows'],2); expect(d['complete_row_totals']['difference'],21)
    check('Incomplete rows: explicitly excluded from comparison',missing)
    def finite():
        df=pd.DataFrame({'g':['a','b','c'],'revenue':[10,float('inf'),20],'cost':[3,2,float('-inf')]})
        d=compare(local_analysis(df,'revenue','cost','g',None))
        expect(d['excluded_rows'],2); expect(d['complete_row_totals']['difference'],7)
    check('Non-finite input: excluded from comparison',finite)
    check('Zero revenue: undefined margin handled',lambda:expect(compare(local_analysis(pd.DataFrame({'g':['a'],'revenue':[0],'cost':[1]}),'revenue','cost','g',None))['complete_row_totals']['margin_pct'],None))
    check('Invalid metric: rejected',lambda:reject(lambda:local_analysis(sample,'product',None,None,None)))
    check('Same metric and cost: rejected',lambda:reject(lambda:local_analysis(sample,'revenue','revenue','product',None)))
    def monthly():
        df=pd.DataFrame({'date':['2025-02-01','2025-01','2025-02-28','invalid'],'revenue':[20,10,30,99]})
        d=evidence(local_analysis(df,'revenue',None,None,'date'),'create_chart')
        expect(d['rows'],[{'label':'2025-01','value':10.0},{'label':'2025-02','value':50.0}]); expect(d['excluded_rows'],1)
    check('Monthly trend: sorted dates and invalid-date exclusion',monthly)
    def truncation():
        df=pd.DataFrame({'g':[f'g{i}' for i in range(25)],'revenue':range(1,26)})
        d=evidence(local_analysis(df,'revenue',None,'g',None),'create_chart')
        expect(d['groups'],25); expect(d['returned_groups'],20); expect(d['rows'][0]['value'],25)
    check('Bar chart evidence: group truncation disclosed',truncation)
    def recovered():
        saved='Analysis incomplete: HTTP 429. No final AI report generated.\nCalculated evidence (not a completed answer):\n'+json.dumps(result['evidence'])
        reason, ev=parse_saved_evidence(saved)
        text=evidence_report(ev,reason,recovered=True)
        assert 'HTTP 429' in text and '6,700.00' in text and 'not been independently verified' in text
    check('Simulated HTTP 429: saved-evidence recovery and disclaimer',recovered)
    check('No saved evidence: malformed recovery input rejected',lambda:reject(lambda:parse_saved_evidence('Analysis incomplete: HTTP 429. No successful tool evidence.')))
    def kpis():
        s=financial_summary(result['evidence']); assert s is not None
        expect(s[0]['difference'],6700); expect(s[1],0)
        expect(financial_summary(result['evidence']+result['evidence']),None)
    check('Financial KPI cards: unambiguous totals only',kpis)
    def memory():
        q='Compare profitability again.'
        previous={'question':'What is profit?', 'result':{**result,'local':False,'answer':'Completed'}}
        context=followup_context(q,[previous]); assert 'calculated_evidence' in context and q in context
        expect(followup_context(q,[{'question':'Previous','result':result}]),q)
        expect(followup_context(q,[{'question':'Previous','result':{**previous['result'],'answer':'Analysis incomplete: HTTP 429'}}]),q)
    check('Follow-up context: completed evidence only (simulated history)',memory)
    def unchanged():
        df=sample.copy(deep=True); before=df.copy(deep=True)
        local_analysis(df,'revenue','cost','product',None)
        pd.testing.assert_frame_equal(df,before)
    check('Source dataframe: local analysis does not mutate input',unchanged)
    csv=args.csv
    if csv is None:
        filename='agentic_analytics_test_sales.csv'
        csv=next((p for p in [ROOT/filename,ROOT/'datasets'/filename,Path.home()/'Downloads'/filename] if p.is_file()),None)
    source=None
    if csv is not None:
        def large():
            nonlocal source
            df=pd.read_csv(csv)
            source={'filename':csv.name,'sha256':hashlib.sha256(csv.read_bytes()).hexdigest(),'rows':len(df)}
            expect(len(df),1200)
            r=local_analysis(df,'revenue','cost','product','month')
            d=compare(r)['complete_row_totals']
            for k,v in {'revenue':3043128.75,'cost':1962560,'difference':1080568.75,'margin_pct':1080568.75/3043128.75*100}.items(): expect(d[k],v)
            t=evidence(r,'create_chart'); expect(t['groups'],12)
            expect(max(t['rows'],key=lambda x:x['value'])['label'],'2025-11')
            expect(min(t['rows'],key=lambda x:x['value'])['label'],'2025-06')
            expect(r['calls'],0)
        check('Original synthetic CSV: totals and 12-month trend benchmark',large)
    else:
        print('[SKIP] Original synthetic CSV not found; built-in fixture tests still ran.')
    passed=sum(x['status']=='PASS' for x in RESULTS); failed=len(RESULTS)-passed
    report={'scope':'Offline deterministic helper regression tests, including simulated recovery and history. Not a live LLM, LangGraph, browser, security or chart relevance benchmark.',
            'gemini_api_calls':0,'passed':passed,'failed':failed,'total':len(RESULTS),'large_csv':source,'tests':RESULTS,
            'live_agent_evaluation':'NOT RUN','browser_evaluation':'NOT RUN'}
    out=ROOT/'evaluation'; out.mkdir(exist_ok=True)
    (out/'offline_results.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    lines=['# Agentic Analytics â€” Offline evaluation','',report['scope'],'',f'**Result:** {passed}/{len(RESULTS)} passed Â· {failed} failed Â· 0 Gemini calls.','','| Test | Result |','|---|---|']
    lines += [f"| {r['test']} | {r['status']} |" for r in RESULTS]
    if failed:
        lines += ['','## Failures']+[f"- {r['test']}: {r['detail']}" for r in RESULTS if r['status']=='FAIL']
    lines += ['','## Limitations','Live model tool selection, final-answer accuracy, API latency, browser behavior and persistent memory were not evaluated.','The recovery and context tests use simulated inputs; they do not reproduce a live service failure.','The optional sales benchmark is synthetic, not customer data.']
    (out/'offline_report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(f'\nOFFLINE RESULT: {passed}/{len(RESULTS)} passed | {failed} failed | 0 Gemini API calls')
    print('Saved evaluation/offline_results.json and evaluation/offline_report.md')
    return 1 if failed else 0

if __name__=='__main__':
    raise SystemExit(main())

