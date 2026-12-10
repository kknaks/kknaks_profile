"""통키 보고서 그림. 실행: eval/scripts/.venv/bin/python eval/report/scripts/figures.py"""
from pathlib import Path
import json, re, collections, hashlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager, ticker
from matplotlib.patches import FancyBboxPatch, Patch
from matplotlib.lines import Line2D
from matplotlib.text import Text
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'report/figures'
OUT.mkdir(exist_ok=True)
SOURCES = [ROOT/'report/facts.json', ROOT/'report/scripts/r2data.json', ROOT/'tuning/survey-1-data.json', next(p/'orchestration/work/tongky/eval-plan.html' for p in ROOT.parents if (p/'orchestration/work/tongky/eval-plan.html').exists())]
# 프로젝트에서 저장소 루트까지 올라가므로 실행 위치에 의존하지 않는다.
HASHES = {str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in SOURCES}
F, R, SUR = [json.loads(p.read_text()) for p in SOURCES[:3]]
N = F['settings']; KS = list(N); R1 = ['S1','D1','G1']; TUNE=['S3','D2','D3']
A=F['by_setting']['all']; CHECK=F['by_setting']['check']
C={'S':'#2a78d6','D':'#1baf7a','G':'#eb6834'}
VERDICT={'맞음':'#184f95','부분':'#5598e7','틀림':'#b7d3f6','번역 없음':'#c3c2b7'}
FONT=next((x for x in ['Apple SD Gothic Neo','Noto Sans KR'] if any(f.name==x for f in font_manager.fontManager.ttflist)),None)
if FONT is None: raise RuntimeError('지정된 한글 글꼴이 없습니다')
plt.rcParams.update({'font.family':FONT,'font.size':9,'axes.labelsize':9,'xtick.labelsize':8,'ytick.labelsize':8,'legend.fontsize':8,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'axes.axisbelow':True,'axes.grid':True,'grid.color':'#e5e7eb','grid.linewidth':.45,'figure.facecolor':'white','axes.facecolor':'white','text.color':'#303840','axes.labelcolor':'#303840','xtick.color':'#56616b','ytick.color':'#56616b','axes.unicode_minus':False})
WIDTH=16/2.54
META=[]; CLIP=[]
FILENAMES=['flow-experiment','flow-measure','accuracy-latency','heatmap-meaning','r1-verdict','r1-errors','r1-names','r1-latency','r1-cost','r1-missed-names','r1-cause','r2-change','r2-latency','r2-deepl-stage','r2-name-changes','r2-names-pair']
def display_name(s):
 for a,b in [('EXOSOME SKIN','엑소좀 스킨'),('FLX','에프엘엑스'),('HB','에이치비'),('PRP','피알피'),('CO2','씨오투')]: s=s.replace(a,b)
 return s

def color(k): return C[k[0]]
def alpha(k): return .45 if k in R1 else 1

def figure(h=8,**kw): return plt.subplots(figsize=(WIDTH,h/2.54),layout='constrained',**kw)
def percent(ax,axis='y'):
 getattr(ax,axis+'axis').set_major_formatter(ticker.PercentFormatter(100,decimals=0))
 getattr(ax,'set_'+axis+'lim')(0,100)
def legend(ax,**kw): ax.legend(loc='lower center',bbox_to_anchor=(.5,1.01),ncol=kw.pop('ncol',3),frameon=False,**kw)
def bar(ax,x,v,k,**kw): return ax.bar(x,v,color=color(k),alpha=alpha(k),hatch='///' if k=='D2' else None,**kw)
def save(fig,i,caption,source,checks,note=''):
 fig.canvas.draw()
 renderer=fig.canvas.get_renderer(); bbox=fig.bbox
 ignored=set()
 for ax in fig.axes:
  for axis in [ax.xaxis,ax.yaxis]:
   lo,hi=sorted(axis.get_view_interval())
   for tick in axis.get_major_ticks()+axis.get_minor_ticks():
    if not lo-1e-8 <= tick.get_loc() <= hi+1e-8: ignored.update([id(tick.label1),id(tick.label2)])
 for t in fig.findobj(Text):
  if not t.get_visible() or not t.get_text() or id(t) in ignored:continue
  b=t.get_window_extent(renderer)
  if b.x0 < -1 or b.y0 < -1 or b.x1 > bbox.width+1 or b.y1 > bbox.height+1: CLIP.append((i,t.get_text()))
 path=OUT/f'fig{i:02d}-{FILENAMES[i-1]}.png'
 fig.savefig(path,dpi=300,facecolor='white')
 plt.close(fig)
 META.append((i,path.name,caption,source,checks,note))

def cells(k): return [r['e'][k] for r in R['rows'] if r['e'].get(k,{}).get('st')=='ok']
def dist(k,field): return np.array([c[field]/1000 for c in cells(k) if c.get(field) is not None])
def checklat(k,field):
 a=dist(k,field); target=A[k]['latency_first_s' if field=='f' else 'latency_final_s']
 assert len(a)==target['n'] and abs(float(np.median(a))-target['median'])<=.00051
 return f"{N[k]} {'첫 반응' if field=='f' else '완료'} 중앙값 {target['median']:.3f}초({len(a):,}건)"

def flowbox(ax,xy,text,w=.4,h=.12):
 x,y=xy; ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0.008,rounding_size=0.014',edgecolor='#bac5cf',facecolor='#f5f8fb',linewidth=.6));ax.text(x,y,text,ha='center',va='center')
def arrow(ax,a,b): ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'->','color':'#8796a5','lw':.8})

# 01: 숫자는 정본과 설정 목록에서 읽는다.
e=F['eval_set']; nlang=len(e['languages'])-1; neng=len(R1); ntune=len(TUNE)
steps=[f"평가 문장 {e['sentences']:,}개",f'정답 번역 {nlang}개 언어',f"음성 {e['audio_files']:,}개",f'1차 실측\n사전 끔 · {neng}엔진','기계 채점 + LLM 채점','1차 분석','튜닝 설계\n프롬프트 · 단어집',f'2차 실측\n{ntune}조건','기계 채점 + LLM 채점','비교']
fig,ax=figure(15);ax.set_axis_off();ax.set_xlim(0,1);ax.set_ylim(0,1)
coords=[(.25,.91-j*.18) for j in range(5)]+[(.75,.19+j*.18) for j in range(5)]
for xy,s in zip(coords,steps):flowbox(ax,xy,s,w=.4,h=.115)
for j in range(9):
 a,b=coords[j],coords[j+1]
 if j==4:arrow(ax,(a[0]+.21,a[1]),(b[0]-.21,b[1]))
 else:
  sign=1 if b[1]>a[1] else -1;arrow(ax,(a[0],a[1]+sign*.065),(b[0],b[1]-sign*.065))
save(fig,1,'평가 자료 준비부터 1·2차 비교까지의 실험 흐름.','facts.json → eval_set · settings',[f"평가 문장 {e['sentences']}개",f'정답 번역 {nlang}개 언어',f"음성 {e['audio_files']:,}개"])

# 02: 실행 계획의 명시 수치와 설명을 확인한 후 그린다.
html=SOURCES[3].read_text();section=html[html.index('<section id="p3"'):].split('</section>')[0]
chunk=re.search(r'\((0\.\d+)초 조각\)',section).group(1);silence=re.search(r'끝에 무음 (\d+)초',section).group(1)
fig,ax=figure(17);ax.set_axis_off();ax.set_xlim(0,1);ax.set_ylim(0,1)
ss=[f'음성 실시간 송신\n{chunk}초 조각 · 끝 무음 {silence}초',f'엔진 {neng}개 동시 연결\nSoniox · DeepL · GPT','시각 기록\n첫 조각 · 첫 결과 · 말 끝 · 마지막 확정','기록지\n원문 · 정답 · 번역문 · 시각 · 사용량']
ys=[.92,.75,.58,.41]
for y,s in zip(ys,ss):flowbox(ax,(.5,y),s,.86,.115)
for a,b in zip(ys,ys[1:]):arrow(ax,(.5,a-.065),(.5,b+.065))
flowbox(ax,(.25,.21),'기계 채점\n시술명 · 수치 · 지연 · 비용',.43,.12)
flowbox(ax,(.75,.21),'LLM 채점\n뜻 · 부정 · 누락 · 추가 · 시술명',.43,.12)
for x in [.25,.75]:arrow(ax,(.5,.345),(x,.28));arrow(ax,(x,.14),(.5,.085))
flowbox(ax,(.5,.045),'집계 · 비교',.6,.065)
save(fig,2,'같은 음성을 실시간으로 넣고 기록·채점·집계하는 과정.','eval-plan.html → p3 / 4. 실측 → 측정 플로우',[f'음성 조각 {chunk}초',f'끝 무음 {silence}초',f'동시 엔진 {neng}개'],'시술명 LLM 채점은 브리프와 현재 facts.json 지표를 반영했다.')

# 03
fig,ax=figure(9)
for k in TUNE:
 b=F['base'][k];arrow(ax,(A[b]['latency_final_s']['median'],A[b]['meaning_rate']*100),(A[k]['latency_final_s']['median'],A[k]['meaning_rate']*100))
offsets={'S1':(8,-14),'S3':(8,8),'D1':(8,-12),'D2':(8,4),'D3':(8,4),'G1':(-56,8)}
for k in KS:
 x=A[k]['latency_final_s']['median'];y=A[k]['meaning_rate']*100
 ax.scatter(x,y,s=55,edgecolor=color(k),facecolor='white' if k in R1 else color(k),marker='s' if k=='D2' else 'o',zorder=3)
 ax.annotate(N[k],(x,y),xytext=offsets[k],textcoords='offset points',fontsize=9)
ax.set(xlabel='완료 지연 중앙값(초)',ylabel='뜻 맞음(%)',xlim=(.3,3.3),ylim=(30,90));ax.yaxis.set_major_formatter(ticker.PercentFormatter(100,decimals=0))
save(fig,3,'전체 문장 기준 뜻 정확도와 완료 지연 중앙값.','facts.json → by_setting.all',[f"{N[k]}: {A[k]['meaning_rate']*100:.0f}% · {A[k]['latency_final_s']['median']:.3f}초" for k in ['S1','S3','D1','D3']],'엔진별 지원 쌍 수가 다르므로 전체 평균의 비교 범위에 주의한다.')

LANG={'ko':'한국어','zh':'중국어 간체','zh-Hant':'중국어 번체','yue':'광둥어','ja':'일본어','en':'영어','th':'태국어'}
def pairname(p):
 for s in sorted(LANG,key=len,reverse=True):
  if p.startswith(s+'-'):return LANG[s]+' → '+LANG[p[len(s)+1:]]
PAIRS=F['pairs']
# 04
mat=np.array([[np.nan if F['by_pair'][p][k]['meaning_rate'] is None else F['by_pair'][p][k]['meaning_rate']*100 for k in KS] for p in PAIRS])
fig,ax=figure(12);cmap=plt.get_cmap('Blues').copy();cmap.set_bad('#e5e7eb')
im=ax.imshow(mat,vmin=0,vmax=100,cmap=cmap,aspect='auto');ax.grid(False)
ax.set_xticks(range(len(KS)),[N[k].replace(' ','\n',1) for k in KS]);ax.set_yticks(range(len(PAIRS)),[pairname(p) for p in PAIRS]);ax.tick_params(length=0)
for (i,j),v in np.ndenumerate(mat):ax.text(j,i,'미지원' if np.isnan(v) else f'{v:.0f}%',ha='center',va='center',fontsize=8,color='white' if v>=65 else '#303840')
cb=fig.colorbar(im,ax=ax,shrink=.8,pad=.025);cb.set_label('뜻 맞음(%)');cb.ax.yaxis.set_major_formatter(ticker.PercentFormatter(100,decimals=0))
save(fig,4,'언어쌍·설정별 뜻 맞음 비율.','facts.json → by_pair',[f"{pairname(p)} / {N[k]}: {F['by_pair'][p][k]['meaning_rate']*100:.0f}%" for p,k in [('ko-zh','S1'),('ko-yue','D3')]]+['한국어 → 광둥어 / DeepL 1차: 미지원'])

# 05 빈 번역을 틀림에서 떼어 상호 배타적으로 표시한다.
fig,ax=figure(6);left=np.zeros(3);counts={}
for k in R1:
 counts[k]=dict(A[k]['meaning']);empty=collections.Counter(c.get('m') for c in cells(k) if c.get('empty'))
 for verdict,n in empty.items(): counts[k][verdict]-=n
 counts[k]['번역 없음']=A[k]['empty'];assert sum(counts[k].values())==A[k]['cells']
for v,col in VERDICT.items():
 vals=np.array([counts[k].get(v,0)/A[k]['cells']*100 for k in R1]);ax.barh(range(3),vals,left=left,color=col,label=v,height=.55)
 for j,val in enumerate(vals):
  if val>=8:ax.text(left[j]+val/2,j,f'{val:.0f}%',ha='center',va='center',color='white' if v=='맞음' else '#25374b')
 left+=vals
ax.set_yticks(range(3),[N[k] for k in R1]);ax.invert_yaxis();percent(ax,'x');ax.set_xlabel('번역 결과 비율(%)');legend(ax,ncol=4)
save(fig,5,'1차 뜻 판정 구성과 번역 없음의 비중.','facts.json → by_setting.all + r2data.json → empty · m',[f"GPT 번역 없음 {counts['G1']['번역 없음']}건",f"GPT 틀림(빈 번역 제외) {counts['G1']['틀림']}건",f"Soniox 맞음 {counts['S1']['맞음']}건"],'번역 없음은 원자료에서 전부 틀림 판정에 포함되어 있으므로 틀림에서 빼서 표시했다. 분모는 지원하는 전체 칸 수다.')
# 06
fig,ax=figure(7);fields=['omission','addition','negation','empty'];labels=['누락','추가','부정 뒤집힘','번역 없음'];x=np.arange(4)
for j,k in enumerate(R1):
 vals=[A[k][f] for f in fields];b=bar(ax,x+(j-1)*.24,vals,k,width=.23,label=N[k]);ax.bar_label(b,padding=2,fontsize=8)
ax.set_xticks(x,labels);ax.set_ylabel('건수');ax.margins(y=.18);legend(ax)
save(fig,6,'1차 오류 유형별 발생 건수.','facts.json → by_setting.all',[f"{N[k]} {lab}: {A[k][field]}건" for k,field,lab in [('S1','omission','누락'),('D1','negation','부정 뒤집힘'),('G1','empty','번역 없음')]],'오류 유형끼리는 중복될 수 있고 DeepL은 지원 쌍 수가 더 적다.')
# 07
fig,ax=figure(7)
for j,k in enumerate(R1):
 vals=[A[k]['names_machine_rate']*100,A[k]['names_llm_rate']*100];b=bar(ax,np.arange(2)+(j-1)*.24,vals,k,width=.23,label=N[k]);ax.bar_label(b,labels=[f'{v:.0f}%' for v in vals],padding=2,fontsize=8)
ax.set_xticks([0,1],['기계 채점','LLM 채점']);ax.set_ylabel('시술명 정확도(%)');percent(ax);legend(ax)
save(fig,7,'1차 시술명 정확도의 기계·LLM 채점 비교.','facts.json → by_setting.all',[f"{N[k]} {field}: {A[k][field]*100:.0f}%" for k,field in [('S1','names_machine_rate'),('S1','names_llm_rate'),('D1','names_llm_rate')]])

# 08 · 13: 지표별 공통 구간. 범위 밖 값은 양 끝 칸에 합산하며 원자료는 유지한다.
def bounded_hist(ax,vals,lo,hi,step,**style):
 bins=np.linspace(lo,hi,round((hi-lo)/step)+1)
 shown=np.clip(vals,lo,np.nextafter(float(hi),float(lo)))
 counts,_,_=ax.hist(shown,bins=bins,**style)
 assert int(counts.sum())==len(vals), '히스토그램 표본 누락'
 ax.set_xlim(lo,hi)
 ticks=list(np.arange(0,hi+0.01,2))
 if lo<0:ticks=[lo]+ticks
 ax.set_xticks(ticks,[f'{v:g}' if v!=hi else f'{hi:g}초+' for v in ticks])
 return int(np.sum(vals<lo)),int(np.sum(vals>hi))
def histograms(keys,i):
 fig,axes=figure(4+len(keys)*2.8,nrows=len(keys),ncols=2,sharex='col')
 tails=[]
 for row,k in enumerate(keys):
  for col,field in enumerate(['f','c']):
   ax=axes[row,col];checklat(k,field);vals=dist(k,field);lo,hi,step=(0,12,.25) if field=='f' else (-.5,6,.125)
   under,over=bounded_hist(ax,vals,lo,hi,step,color=color(k),alpha=alpha(k),hatch='///' if k=='D2' else None,linewidth=.2,edgecolor='white');tails.append(f'{N[k]} {"첫 반응" if field=="f" else "완료"}: 하한 미만 {under}건 · 상한 초과 {over}건');m=A[k]['latency_first_s' if field=='f' else 'latency_final_s']['median'];ax.axvline(m,color=color(k),ls='--',lw=1)
   ax.text(.98,.89,f'중앙값 {m:.2f}초',transform=ax.transAxes,ha='right',va='top',fontsize=8)
   if col==0:ax.set_ylabel(N[k]+'\n건수')
   if row==len(keys)-1:ax.set_xlabel(('첫 반응' if field=='f' else '완료')+' 지연(초)')
   ax.yaxis.set_major_locator(ticker.MaxNLocator(3,integer=True))
 save(fig,i,'설정별 첫 반응·완료 지연 분포와 중앙값.' if i==13 else '1차 엔진별 첫 반응·완료 지연 분포와 중앙값.','r2data.json → rows[].e[].f · c / facts.json 중앙값',[checklat(k,f) for k,f in [(keys[0],'f'),(keys[-1],'c'),(keys[1],'c')]],'전체 문장, 지원·정상 칸 중 지연이 있는 건. 첫 반응 0~12초(0.25초 구간), 완료 -0.5~6초(0.125초 구간). 상한 초과는 마지막 칸, 하한 미만은 첫 칸에 합산했다. 원자료는 바꾸지 않았으며 중앙값은 원자료 기준이다. 같은 열의 가로축·구간은 같고 세로축은 패널별 건수다. '+ ' / '.join(tails))
histograms(R1,8)
# 09
fig,ax=figure(6)
for j,k in enumerate(R1):
 v=A[k]['cost_per_run_usd']
 if v is None:ax.text(j,.0003,'단가 미정',ha='center',va='bottom');continue
 b=bar(ax,[j],[v],k,width=.5);ax.bar_label(b,labels=[f'${v:.4f}'],padding=3,fontsize=9)
ax.set_xticks(range(3),['Soniox 실제','DeepL 단가 미정','GPT 예상']);ax.set_ylabel('회당 비용($)');ax.yaxis.set_major_formatter(ticker.StrMethodFormatter('${x:.3f}'));ax.margins(y=.25)
save(fig,9,'1차 회당 비용: Soniox 실제 금액과 GPT 예상 금액.','facts.json → by_setting.all.cost_per_run_usd · cost_totals',[f"Soniox ${A['S1']['cost_per_run_usd']:.4f}",f"GPT ${A['G1']['cost_per_run_usd']:.4f}",'DeepL 단가 미정'],'비용 정본의 회당 값은 소수 넷째 자리 반올림값이다. DeepL 미정은 0달러 막대로 그리지 않았다.')
# 10
items=F['name_top_missed_round1'];fig,ax=figure(17);y=np.arange(len(items))
for j,(k,key) in enumerate([('S1','soniox'),('D1','deepl'),('G1','gpt')]):
 ax.scatter([r[key]['틀림']+r[key]['빠짐'] for r in items],y+(j-1)*.2,label=N[k],color=color(k),alpha=alpha(k),marker=['o','s','^'][j],s=28)
ax.set_yticks(y,[display_name(r['name']) for r in items]);ax.invert_yaxis();ax.set_xlabel('틀림 + 빠짐(회)');ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True));legend(ax)
save(fig,10,'1차에서 자주 놓친 시술명 20개의 엔진별 실패 횟수.','facts.json → name_top_missed_round1',[f"{items[0]['name']} / {eng}: {sum(items[0][key].values())}회" for eng,key in [('Soniox','soniox'),('DeepL','deepl'),('GPT','gpt')]],'정본의 상위 20개 순서를 유지했다. 엔진별 지원 쌍 수가 다르다.')
# 11
cause=[];excluded=[]
for direction in ['한국어 → 외국어','외국어 → 한국어']:
 for engine in ['soniox','deepl']:
  counter=collections.Counter()
  for key,items0 in SUR['A_names'].items():
   eng,p=key.split(':',1)
   if eng!=engine or p.startswith('ko-')!=(direction=='한국어 → 외국어'):continue
   for item in items0:counter.update(item['cause'])
  cause.append((direction,engine,counter));excluded.append(sum(v for k,v in counter.items() if k not in ['인식','번역']))
fig,ax=figure(7);left=np.zeros(4)
for typ,hatch in [('인식',''),('번역','///')]:
 vals=[r[2][typ]/(r[2]['인식']+r[2]['번역'])*100 for r in cause]
 for j,((direction,eng,counter),v) in enumerate(zip(cause,vals)):
  ax.barh(j,v,left=left[j],color=C['S' if eng=='soniox' else 'D'],alpha=.45 if typ=='인식' else 1,hatch=hatch,height=.6)
  ax.text(left[j]+v/2,j,f'{v:.0f}%',ha='center',va='center',color='#24333e',bbox={'facecolor':'white','edgecolor':'none','pad':1.5})
 left+=vals
ax.set_yticks(range(4),[d+'\n'+('Soniox' if en=='soniox' else 'DeepL') for d,en,c in cause]);ax.invert_yaxis();percent(ax,'x');ax.set_xlabel('분류 가능한 시술명 실패 중 비율(%)');legend(ax,handles=[Patch(facecolor='#b7c4cf',label='인식 틀림'),Patch(facecolor='#b7c4cf',hatch='///',label='번역 틀림')],ncol=2)
save(fig,11,'1차 시술명 실패 중 인식·번역 오류의 방향별 구성.','survey-1-data.json → A_names[].cause',[f'{d} / {en}: 인식 {c["인식"]}건 · 번역 {c["번역"]}건' for d,en,c in cause[:3]],f'분모는 인식+번역 원인 건수. 원문표기없음·미상 {sum(excluded)}건 제외(각 행 {excluded}). 동일 문장에 이름이 여러 개면 여러 건이다.')
# 12
fig,axes=figure(14,nrows=3,sharex=True,sharey=True)
metrics=['meaning_rate','names_llm_rate','names_machine_rate','numbers_rate'];labs=['뜻 맞음','시술명\nLLM 채점','시술명\n기계 채점','수치']
for ax,keys in zip(axes,[['S1','S3'],['D1','D2'],['D1','D3']]):
 for j,k in enumerate(keys):
  vals=[CHECK[k][m]*100 for m in metrics];b=bar(ax,np.arange(4)+(j-.5)*.32,vals,k,width=.30,label=N[k]);ax.bar_label(b,labels=[f'{v:.0f}%' for v in vals],padding=2,fontsize=8)
 percent(ax);ax.set_ylabel('정확도(%)');legend(ax,ncol=2)
 ax.set_xticks(range(4),labs);ax.tick_params(axis='x',labelbottom=True)
axes[-1].set_xticks(range(4),labs)
save(fig,12,'확인용 87문장 기준 1차와 각 튜닝 조건의 정확도 비교.','facts.json → by_setting.check',[f"{N[k]} {field}: {CHECK[k][field]*100:.0f}%" for k,field in [('S1','meaning_rate'),('S3','meaning_rate'),('D3','names_llm_rate')]],'DeepL 튜닝2는 지원 쌍이 1개 늘어 1차와 전체 분모가 다르다. 동일 쌍 비교는 그림 16을 함께 본다.')
histograms(KS,13)
# 14
fig,axes=figure(8,nrows=2,sharex=True);stage=[];stage_tails=[]
for j,(ax,label,key) in enumerate(zip(axes,['받아쓰기 확정','번역 응답'],['deepl3_stage_recognize_s','deepl3_stage_translate_s'])):
 vals=np.array([c['stg'][j]/1000 for c in cells('D3') if c.get('stg') and c['stg'][j] is not None]);target=A['D3'][key];assert len(vals)==target['n'] and abs(np.median(vals)-target['median'])<.00051
 stage.append(vals);under,over=bounded_hist(ax,vals,0,6,.125,color='#08734f' if j else '#a7dfcb',edgecolor='white',linewidth=.2);stage_tails.append(f'{label}: 0초 미만 {under}건 · 6초 초과 {over}건');ax.axvline(target['median'],color=color('D3'),ls='--');ax.set_ylabel(label+'\n건수');ax.text(.98,.85,f"중앙값 {target['median']:.2f}초",transform=ax.transAxes,ha='right',fontsize=8)
axes[-1].set_xlabel('단계별 지연(초)');axes[-1].set_xlim(0,6)
save(fig,14,'DeepL 튜닝2의 받아쓰기 확정·번역 응답 지연 분포.','r2data.json → D3.stg / facts.json → deepl3_stage_*',[f"{lab}: 중앙값 {A['D3'][key]['median']:.3f}초 · {A['D3'][key]['n']}건" for lab,key in [('받아쓰기','deepl3_stage_recognize_s'),('번역','deepl3_stage_translate_s')]],'받아쓰기는 말 끝부터 확정까지, 번역은 확정부터 응답까지다. 0~6초를 0.125초 구간으로 표시하고 6초 초과는 마지막 칸, 0초 미만은 첫 칸에 합산했다. 중앙값은 원자료 기준이며 받아쓰기는 옅은 초록, 번역은 진한 초록이다. '+ ' / '.join(stage_tails))
# 15: 서로 다른 이름 순위를 같은 행에서 비교하지 않게 좌우에 각각 이름을 붙인다.
fig,axes=figure(23.5,nrows=3)
for ax,k in zip(axes,TUNE):
 up=F['name_changes'][k]['top_improved'][:10];down=F['name_changes'][k]['top_regressed'][:10];y=np.arange(10)
 ax.barh(y,[-v for _,v in down],color=color(k),alpha=.45,height=.54);ax.barh(y,[v for _,v in up],color=color(k),hatch='///' if k=='D2' else None,height=.54)
 for j,(name,v) in enumerate(down):ax.text(-v-.35,j,display_name(name),ha='right',va='center',fontsize=8)
 for j,(name,v) in enumerate(up):ax.text(v+.35,j,display_name(name),ha='left',va='center',fontsize=8)
 ax.set_xlim(-27,44);ax.set_yticks([]);ax.invert_yaxis();ax.axvline(0,color='#98a2ac',lw=.6);ax.set_xlabel('나빠짐 ← 변화 횟수 → 나아짐');ax.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x,pos:f'{abs(x):.0f}'));legend(ax,handles=[Patch(facecolor=color(k),hatch='///' if k=='D2' else None,label=N[k])],ncol=1)
save(fig,15,'각 튜닝 조건에서 나아진 이름·나빠진 이름 상위 10개.','facts.json → name_changes',[f"{N[k]}: 나아짐 1위 {F['name_changes'][k]['top_improved'][0][0]} {F['name_changes'][k]['top_improved'][0][1]}회 · 나빠짐 1위 {F['name_changes'][k]['top_regressed'][0][0]} {F['name_changes'][k]['top_regressed'][0][1]}회" for k in TUNE],'기계 채점이 맞음으로 바뀐 횟수와 맞음에서 벗어난 횟수. 좌우 이름 목록은 독립 순위이며 전체 문장 중 공통 지원 칸만 비교했다. 영문 약자가 들어간 시술명은 그림에서 한글 독음으로 표시하고 정본 이름은 대조 값에 보존했다.')
# 16
fig,axes=figure(15,ncols=3,sharey=True,sharex=True)
for ax,k in zip(axes,TUNE):
 b=F['base'][k]
 for j,p in enumerate(PAIRS):
  v1=F['by_pair'][p][b]['names_llm_rate'];v2=F['by_pair'][p][k]['names_llm_rate']
  if v1 is None or v2 is None:continue
  ax.plot([v1*100,v2*100],[j,j],color=color(k),lw=1,alpha=.7);ax.scatter(v1*100,j,facecolor='white',edgecolor=color(k),s=25,zorder=3);ax.scatter(v2*100,j,color=color(k),marker='s' if k=='D2' else 'o',s=25,zorder=3)
 ax.set_xlabel('시술명 정확도(%)');percent(ax,'x');ax.set_xticks([0,50,100]);legend(ax,handles=[Line2D([],[],color=color(k),lw=0,marker='s' if k=='D2' else 'o',label=N[k])],ncol=1)
axes[0].set_yticks(range(12),[pairname(p) for p in PAIRS]);axes[0].invert_yaxis()
fig.legend(handles=[Line2D([],[],color='#607080',marker='o',mfc='white',lw=0,label='1차'),Line2D([],[],color='#607080',marker='o',lw=0,label='튜닝')],loc='outside upper center',ncol=2,frameon=False)
save(fig,16,'언어쌍별 시술명 LLM 채점 정확도의 1차·튜닝 비교.','facts.json → by_pair',[f"{pairname(p)} / {N[k]}: {F['by_pair'][p][k]['names_llm_rate']*100:.0f}%" for p,k in [('ko-zh','S1'),('ko-zh','S3'),('ko-zh','D3')]],'비교 전후 중 하나라도 미지원이면 빈칸이다. 따라서 DeepL 튜닝2의 한국어→광둥어 신규 지원 값도 이 그림에는 표시하지 않았다.')

# 픽셀·메타데이터·입력 불변성 검사. 글리프 누락 경고는 실행 시 오류로 취급한다.
assert len(META)==16
for _,name,*_ in META:
 with Image.open(OUT/name) as im:
  assert abs(im.width-WIDTH*300)<1.1
  assert all(abs(v-300)<.1 for v in im.info['dpi'])
assert not CLIP, f'캔버스 밖 텍스트: {CLIP}'
for p in SOURCES:assert HASHES[str(p)]==hashlib.sha256(p.read_bytes()).hexdigest(),f'입력 변경: {p}'
lines=['# 통키 평가 보고서 그림', '',f'공통 규격: 흰 바탕 · {FONT} · 본문 9pt · 눈금 8pt · 가로 16cm(1,889px) · 300dpi. 그림 안 제목 없이 축·범례·필요한 값만 표시한다.', '', '재생성: 저장소 루트에서 `para/projects/summer-star/interpret-pwa/eval/scripts/.venv/bin/python para/projects/summer-star/interpret-pwa/eval/report/scripts/figures.py`.', '', '숫자는 지정 정본·원자료에서 읽는다. 비율은 정수 반올림, 지연은 초, 비용은 달러다. LLM 채점·기계 채점으로 용어를 통일했다.', '']
for i,name,caption,source,checks,note in sorted(META):
 lines += [f'## 그림 {i:02d}', '',f'- 파일: [{name}]({name})',f'- 캡션: {caption}',f'- 쓴 데이터: {source}',f'- 대조한 값: {" / ".join(checks)}']
 if note:lines.append(f'- 해석·처리: {note}')
 lines.append('')
lines+=['## 검증', '', '16장 생성·가로 픽셀·300dpi·캔버스 내 텍스트·입력 SHA-256 불변 검사를 통과했다. 히스토그램은 원자료 개수와 중앙값을 facts.json과 수치 대조했다. 한글 글리프 경고 없이 생성되며 실물 이미지 검수 결과는 작업 보고서에 남긴다.', '', '입력 파일 SHA-256:', '']
for p in SOURCES:lines.append(f'- `{p.name}`: `{HASHES[str(p)]}`')
(OUT/'figures.md').write_text('\n'.join(lines)+'\n')
print(f'생성 완료: {len(META)}장 / 글꼴 {FONT} / 캔버스 잘림 {len(CLIP)}건')
