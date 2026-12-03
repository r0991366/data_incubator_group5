"""Reproducible vector architecture assets. Diagrams describe flows, not screenshots."""
from html import escape
from pathlib import Path
import math

HERE = Path(__file__).resolve().parent
PALETTE = {'blue':'#eaf2ff','green':'#e4f5ef','amber':'#fff4d9','gray':'#eef1f5'}

def box(x, y, title, lines, color='blue', dashed=False):
    out = [f'<rect x="{x}" y="{y}" width="310" height="160" rx="16" fill="{PALETTE[color]}" stroke="#344d70" stroke-width="2"'+(' stroke-dasharray="9 6"' if dashed else '')+'/>' ,f'<text x="{x+22}" y="{y+35}" class="label">{escape(title)}</text>']
    for i, line in enumerate(lines):
        out.append(f'<text x="{x+22}" y="{y+70+i*27}" class="body">{escape(line)}</text>')
    return ''.join(out)

def arrow(x1, y1, x2, y2, label=''):
    angle = math.atan2(y2-y1,x2-x1)
    pts = [(x2,y2),(x2-13*math.cos(angle)+6*math.sin(angle),y2-13*math.sin(angle)-6*math.cos(angle)),(x2-13*math.cos(angle)-6*math.sin(angle),y2-13*math.sin(angle)+6*math.cos(angle))]
    return f'<path d="M{x1},{y1} L{x2},{y2}" stroke="#344d70" stroke-width="3" fill="none"/><polygon points="'+ ' '.join(f'{x},{y}' for x,y in pts)+'" fill="#344d70"/>'+ (f'<text x="{(x1+x2)/2}" y="{(y1+y2)/2-12}" class="small" text-anchor="middle">{escape(label)}</text>' if label else '')

def write(name, title, subtitle, nodes, arrows, note):
    svg = '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900"><defs><marker id="a" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0 0L10 4L0 8Z" fill="#344d70"/></marker></defs><style>text{font-family:Arial,sans-serif;fill:#162c48}.title{font-size:38px;font-weight:700}.subtitle{font-size:23px}.label{font-size:24px;font-weight:700}.body{font-size:21px}.small{font-size:19px}</style><rect width="1600" height="900" fill="#ffffff"/>'
    svg += f'<text x="65" y="72" class="title">{escape(title)}</text><text x="65" y="118" class="subtitle">{escape(subtitle)}</text>'
    svg += ''.join(box(*n) for n in nodes)+''.join(arrow(*a) for a in arrows)
    svg += f'<line x1="65" y1="775" x2="1535" y2="775" stroke="#d6e0ec"/><text x="65" y="818" class="small">{escape(note)}</text><text x="65" y="855" class="small">UCLL Data Incubator · Group 5 · 3 December 2026 · Explanatory diagram, not execution evidence</text></svg>'
    for kind, size, weight in [('title',38,700),('subtitle',23,400),('label',24,700),('body',21,400),('small',19,400)]:
        svg=svg.replace(f'class="{kind}"',f'font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="#162c48"')
    (HERE/(name+'.svg')).write_text(svg,encoding='utf-8')

write('plain','A · Plain local LLM','A fresh question reaches Ollama without course passages or tools.',[
    (65,285,'Student question',['Original benchmark wording','Fresh conversation'],'blue'),
    (450,285,'Ollama API',['Local qwen2.5:3b','Temperature 0.1 · ctx4096'],'green'),
    (835,285,'Model generation',['Pretrained model knowledge','No document lookup'],'blue'),
    (1220,285,'Recorded answer',['Unedited text + timing','Scored against source key'],'amber')],
    [(375,365,445,365),(760,365,830,365),(1145,365,1215,365)],
    'Condition A has no RAG, MCP, uploaded files or answer-bearing conversation history.')

write('rag','B · Florian’s preserved RAG pipeline','Retrieval adds source-labelled course text before the local model answers.',[
    (65,200,'Lecture texts',['Original extracted L5 + L10','53 slides / page separators'],'blue'),
    (450,200,'Slide chunks',['One slide per chunk','Supplement run is separate'],'blue'),
    (835,200,'Retrieval ranking',['Hybrid: embeddings + BM25','Fresh main benchmark: BM25'],'green'),
    (1220,200,'Top four slides',['Source labels + exact text','No answer key indexed'],'green'),
    (1220,505,'Grounded prompt',['Question + retrieved text','Florian grounding instructions'],'blue'),
    (835,505,'Ollama generation',['Local qwen2.5:3b','Same benchmark settings'],'green'),
    (450,505,'Evidence record',['Answer + retrieved passages','Timing and scoring separate'],'amber')],
    [(375,280,445,280),(760,280,830,280),(1145,280,1215,280),(1375,360,1375,500),(1220,585,1150,585),(835,585,765,585)],
    'Python runner calls Ollama directly. Open WebUI native Knowledge RAG is a separate implementation.')

write('mcp','D · Actual MCP tool-calling workflow','Verified SDK flow and native Open WebUI API tool execution; no visual UI check.',[
    (65,200,'External question',['NIST LEW.DAT example','Ask autocorrelation at lag5'],'blue'),
    (450,200,'Local model tool choice',['qwen2.5:3b native tool call','fetch_nist_autocorrelation'],'green'),
    (835,200,'Native MCP client',['SDK or Open WebUI backend','Initialize, tools/list, tools/call'],'green'),
    (1220,200,'Read-only MCP server',['Fixed NIST HTTPS URL','No shell / filesystem tools'],'green'),
    (1220,505,'Live educational page',['NIST autocorrelation table','Tool returns untrusted data'],'blue'),
    (835,505,'Model sees tool result',['Answer: lag5 = -0.90','WebUI final run cites URL'],'green'),
    (450,505,'Saved evidence',['Protocol + tool + model trace','Manual page fallback separate'],'amber')],
    [(375,280,445,280),(760,280,830,280),(1145,280,1215,280),(1375,360,1375,500),(1220,585,1150,585),(835,585,765,585)],
    'SDK run omitted URL; final native WebUI run included it. Saved-page fallback is distinct from actual MCP evidence.')

write('exam-coach','Complete Exam Coach · implementation boundaries','Local inference, course-only retrieval template and separate live-coach intervention.',[
    (65,200,'Student / presenter',['Question or quiz attempt','One operator controls demo'],'blue'),
    (450,200,'Open WebUI v0.13.5',['Knowledge + presets tested','Visual UI check unavailable'],'green'),
    (835,200,'Coach instructions',['Ask one question, then wait','Feedback + citations + limits'],'green'),
    (1220,200,'Native Ollama',['qwen2.5:3b (benchmark)','dolphin-llama3:8b (live)','No cloud LLM API'],'green'),
    (1220,505,'Local course evidence',['Florian Python retrieval OR','WebUI native Knowledge RAG'],'blue'),
    (835,505,'Optional MCP evidence',['Fixed NIST read-only tool','Native WebUI MCP API tested'],'green'),
    (450,505,'Student feedback',['Attempt → evaluation → cite','Transcript and limits inspected'],'amber')],
    [(375,280,445,280),(760,280,830,280),(1145,280,1215,280),(1375,505,1375,365),(1145,505,1310,365),(1310,365,1310,435),(1310,435,605,435),(605,435,605,500)],
    'API ingestion and tool execution verified; quiz compliance is partial. Visual screenshots and recordings are missing.')

assert len(list(HERE.glob('*.svg'))) == 4
print('Created four standalone SVGs')
