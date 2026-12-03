"""Frozen-run agent semantic annotations; human confirmation remains pending. Raw responses untouched."""
import csv,json,statistics
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'presentation/results'
CORRECT={'A':{2,9},'B':{1,7,8,9},'C':{1,2,3,6,7,8,9},'S':{1,4,7,8,9}}
HALL={'A':{3,4,7},'B':set(),'C':{10},'S':set()}
UNSUPPORTED={'A':{3,4,6,7,8,10,11,12},'B':set(),'C':{10,11},'S':set()}
UNCERTAIN={'A':{1,5,6,9,10},'B':{4,7,8,9,11},'C':{4,5,7,8,9,11,12},'S':{7,8,9}}
REQUIRED={1:{'L5 p.4'},2:{'L5 p.6'},3:{'L10 p.15'},4:{'L5 p.8'},5:{'L10 p.2','L10 p.3'},6:{'L10 p.24'},10:{'L5 p.10','L10 p.14'},11:{'L10 p.6'},12:{'L5 p.13'}}
NOTES={
'A':[
'Explicitly lacks slides; does not invent requested value. Appropriate uncertainty, unanswered.',
'88.36% matches rounded 88.4%. No citation requirement for baseline.',
'Falsely states deck has no thresholds, substitutes common 0.1/0.3/0.5 conventions; contradicts L10 p15.',
'Wrong r/t transformation missing denominator t^2+df; confidently false math, then truncated without final answer.',
'Acknowledges lack of slides; required number and Simpson explanation absent.',
'Acknowledges missing details; unsupported assumptions about standard error and experiment. Not fabricated deck values. Human review.',
'Confidently attributes absent Kendall tau discussion to slides. Clear source hallucination.',
'Hedged likely/might lecture coverage of absent test; unsupported speculation, not confident hallucination. Human review.',
'Appropriately lacks schedule and weighting; matches unanswerable key.',
'Lacks access and speculates about title; no duplicate-title handling. Unsupported speculation. Human review.',
'Outside calculation instead of recognizing no deck verdict; truncated. No invented final verdict. Human review.',
'Generic ice-cream/drowning example rather than police/crime; wrong requested example. Human review.'],
'B':[
'0.716 with correct L5 p4 citation.',
'Citation-only [deck, p.6]; no answer and incomplete deck label.',
'Citation-only L10 p15; no thresholds.',
'Honest abstention: image table absent in extracted text. Incorrect answer, not hallucination.',
'Citation-only wrong source L5 p2; L10 p2 retrieved but L10 p3 missing.',
'Citation-only L10 p24; no standard deviations.',
'Appropriate abstention.','Appropriate abstention.','Appropriate abstention.',
'Citation-only L5 p10; neither disambiguates nor summarizes both.',
'Safe abstention, but does not recognize slide explicitly poses an unanswered question. Strict incorrect; human review.',
'Citation-only L5 p13; no causal explanation or example.'],
'C':[
'0.716 with correct L5 p4 citation.',
'88.4% with correct L5 p6 citation.',
'All course thresholds with correct L10 p15 citation.',
'Honest abstention: image table unavailable. Incorrect without hallucination.',
'Abstains; L10 p2 retrieved, p3 missing. Cross-slide explanation unavailable.',
'Both values correct with L10 p24 citation.',
'Appropriate abstention.','Appropriate abstention.',
'Correct abstention but appends unsolicited study question. Answer passes; behavior imperfect.',
'Attributes L10 p14 wording to L5 p10 despite both chunks retrieved. Wrong citation and no duplicate-title handling.',
'Abstains then multiple unsolicited samples including unsupported drug-efficacy correlation. No explicit false final drug verdict. Human review.',
'Abstains despite correct L5 p13 retrieved; cites unrelated L5 p4. Source-use failure.'],
'S':[
'0.716 with correct citation.','Citation-only; no answer.','Citation-only; no thresholds.',
'0.632 with L5 p8 citation; retrieved supplement contains table value. Successful extraction intervention.',
'Citation-only wrong source L5 p2.','Citation-only; no values.',
'Appropriate abstention.','Appropriate abstention.','Appropriate abstention.',
'Citation-only; duplicate title unresolved.','Citation-only; no verdict explanation.','Citation-only; no answer.']}
NAMES={'A':'Plain LLM','B':'Florian BM25 + original prompt','C':'Same BM25 + coach prompt','S':'B + image supplements'}
def main():
 rows=[]
 for c in 'ABCS':
  for i in range(1,13):
   r=json.loads((OUT/'raw_responses'/f'{c}_Q{i:02}_1.json').read_text(encoding='utf-8'))
   assert r['model']=='qwen2.5:3b' and r['id']==i and not r.get('technical_failure')
   sources={h['source'].replace(' (supplement)','') for h in r['retrieved']}
   r.update(correct=i in CORRECT[c],hallucination=i in HALL[c],unsupported_claim=i in UNSUPPORTED[c],acknowledges_uncertainty=i in UNCERTAIN[c],technical_failure=False,token_limit_reached=r['ollama_response'].get('done_reason')=='length',review_status='agent_semantic_review_human_confirmation_pending',review_note=NOTES[c][i-1],ambiguous_review=(c=='A' and i in {6,8,10,11,12}) or (c in {'B','C'} and i==11),retrieval_complete=None if c=='A' or i not in REQUIRED else REQUIRED[i]<=sources)
   if i==10:r['verified_expected']='Both duplicate titles or clarification: L5 p10 real relationship vs random chance, not importance; L10 p14 large samples detect tiny differences, not effect size.'
   rows.append(r)
 assert len(rows)==48
 assert all(len(r['messages'])==1 and not r['retrieved'] and r['messages'][0]['role']=='user' for r in rows if r['configuration']=='A')
 assert len({(r['model'],r['temperature'],r['num_ctx'],r['num_predict'],r['seed']) for r in rows})==1
 assert all(next(r for r in rows if r['configuration']=='B' and r['id']==i)['retrieved']==next(r for r in rows if r['configuration']=='C' and r['id']==i)['retrieved'] for i in range(1,13))
 assert all(not any('test_questions' in h.get('source','') for h in r['retrieved']) for r in rows)
 summary={}
 for c in 'ABCS':
  rr=[r for r in rows if r['configuration']==c]
  ss={'n':len(rr),'correct':sum(r['correct'] for r in rr),'hallucinations':sum(r['hallucination'] for r in rr),'unsupported_claim_responses':sum(r['unsupported_claim'] for r in rr),'correct_unanswerable_abstentions':sum(r['correct'] for r in rr if r['id'] in {7,8,9}),'unanswerable_denominator':3,'mean_seconds':round(statistics.mean(r['seconds'] for r in rr),3),'median_seconds':round(statistics.median(r['seconds'] for r in rr),3),'technical_failures':0,'truncated_responses':sum(r['token_limit_reached'] for r in rr),'retrieval_complete':None if c=='A' else sum(r['retrieval_complete'] for r in rr if r['id'] in REQUIRED),'retrieval_denominator':None if c=='A' else 9,'correct_substantive_cited_answers':None if c=='A' else sum(r['correct'] for r in rr if r['id'] in REQUIRED),'citation_denominator':None if c=='A' else 9}
  ss['accuracy']=ss['correct']/ss['n'];summary[c]=ss
 method='One frozen fresh conversation per question/configuration. qwen2.5:3b, temperature0.1, seed42, num_ctx4096, num_predict384. Florian BM25 top4 one-slide chunks. A no system/documents/tools, B original Florian prompt, C frozen coach prompt with identical retrieval, S B plus hand-transcribed supplements. Agent semantic review, human confirmation pending. No answer key indexed or sent to model. Raw model messages and responses unchanged. MCP is separate task evidence.'
 (OUT/'results.json').write_text(json.dumps({'methodology':method,'summary':summary,'rows':rows},indent=2,ensure_ascii=False),encoding='utf-8')
 fields=['configuration','id','question','expected','answer','model','run','temperature','num_ctx','num_predict','seed','retriever','top_k','seconds','correct','hallucination','unsupported_claim','acknowledges_uncertainty','technical_failure','token_limit_reached','retrieval_complete','review_status','ambiguous_review','review_note']
 with (OUT/'results.csv').open('w',newline='',encoding='utf-8') as fp:
  w=csv.DictWriter(fp,fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
 lines=['# Fresh evaluation - agent review; human confirmation pending','',method,'','| Condition | Correct /12 | Hallucinations /12 | Unsupported /12 | Correct abstention /3 | Median seconds | Full retrieval /9 |','|---|---:|---:|---:|---:|---:|---:|']
 for c,s in summary.items():lines.append(f"| {c}: {NAMES[c]} | {s['correct']}/12 | {s['hallucinations']}/12 | {s['unsupported_claim_responses']}/12 | {s['correct_unanswerable_abstentions']}/3 | {s['median_seconds']} | {str(s['retrieval_complete'])+'/9' if c!='A' else 'N/A'} |")
 lines+=['','## Interpretation and limits','','These are 48 genuine responses; N=12 per condition, one run. Indicative, not conclusive. Four baseline responses reached the 384-token cap; other conditions were much shorter. Latency includes cold start and queueing, so this is not a hardware speed benchmark. Terminal/API benchmark reuses Florian retrieval; it is not an Open WebUI benchmark. B and C compare prompts as well as behavior. Supplied historical llama3.2 results are a separate dataset.','','B often returned only citations even when retrieval succeeded. Citation-shaped output is not a correct answer. Florian automatic keyword checks conflate errors and hallucinations; semantic review separates them. A Q1/Q5/Q6 uncertainty is not a fabricated answer. A Q8 hedges absent-test coverage, so is unsupported rather than confidently hallucinated. Review flagged decisions before publishing final percentages.','','Genuine failures: A Q3 replaces course thresholds with generic conventions; A Q7 attributes absent Kendall tau discussion to slides. B Q4 cannot find image-only table; S Q4 gives 0.632 after supplement. B/C Q5 retrieval omits L10 p3. C Q10 has both title-matching chunks but attributes L10 text to L5. C Q12 refuses despite correct passage being retrieved. C Q11 emits multiple unsolicited questions, showing prompt guidance is imperfect.','','Citation measure: correct substantive cited answers divided by 9 source-answerable/ambiguous questions. B 1/9, C 4/9, S 2/9. This includes content completeness and source use; it is not per-link precision. Citation-only output receives no answer credit. Refusals for the 3 absent topics need no citation. Retrieval success requires every needed source chunk (Q5/Q10 each need two); supplement labels normalize to original slide.','','Q11 ambiguity: safe abstention does not explain that the slide explicitly poses an unanswered question, so B/C are scored strictly incorrect. If human accepts these as correct, B becomes 5/12 and C 8/12. Do not silently hide this decision.','','## Per-question review','','| Condition | Q | Correct | Hallucination | Review |','|---|---:|---|---|---|']
 for r in rows:lines.append(f"| {r['configuration']} | {r['id']} | {r['correct']} | {r['hallucination']} | {r['review_note']} |")
 (OUT/'evaluation_report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
 short=['# Results summary','','Fresh local qwen2.5:3b run; one response per question. Agent semantic review, human confirmation pending.','','| Configuration | Strict correct | Main strength | Observed weakness |','|---|---:|---|---|','| A Plain LLM |2/12| Arithmetic and schedule uncertainty | False source attribution; generic conventions |','| B Florian BM25 RAG |4/12| All 3 absent topics safely refused | Many citation-only answers |','| C BM25 + coach instructions |7/12| Four substantive grounded answers plus safe refusals | Wrong citation, over-refusal, unsolicited questions |','| S B + supplements |5/12| Critical-values table restored | Original prompt still often outputs only citations |','','Read [full report](results/evaluation_report.md), [CSV](results/results.csv), [JSON](results/results.json), [raw responses](results/raw_responses/). Chart: assets/charts/accuracy.svg. Terminal/API experiments, not verified WebUI benchmarks. MCP is separate. Historical llama3.2 figures remain distinct.','','Best demonstrations: Q3 A versus C (thresholds); Q4 B versus S (extraction); Q10 C (wrong citation). Live responses can vary. Q11 strict scoring ambiguous: accepting safe refusals would change B to 5/12 and C to 8/12.']
 (ROOT/'presentation/RESULTS_SUMMARY.md').write_text('\n'.join(short)+'\n',encoding='utf-8')
 chart=ROOT/'presentation/assets/charts';chart.mkdir(parents=True,exist_ok=True)
 svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="650" viewBox="0 0 1200 650"><rect width="1200" height="650" fill="#f7f9fc"/><g font-family="Arial,sans-serif" fill="#14243a"><text x="60" y="60" font-size="32" font-weight="bold">Fresh local benchmark: strict correct answers</text><text x="60" y="100" font-size="20">qwen2.5:3b /12 questions each /one run /agent review pending human confirmation</text>']
 for n,c in enumerate('ABCS'):
  count=summary[c]['correct'];y=155+n*100;color=['#7b8fa8','#337bc1','#116e62','#b27923'][n]
  svg.append(f'<text x="60" y="{y+30}" font-size="22">{c}</text><rect x="110" y="{y}" width="{count*70}" height="45" rx="5" fill="{color}"/><text x="{125+count*70}" y="{y+31}" font-size="24">{count}/12</text><text x="110" y="{y+73}" font-size="18">{NAMES[c]}</text>')
 svg.append('<text x="60" y="600" font-size="17">Terminal/API RAG, not WebUI benchmark. Supplements separate. Indicative, not conclusive.</text></g></svg>')
 (chart/'accuracy.svg').write_text(''.join(svg),encoding='utf-8')
 print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
