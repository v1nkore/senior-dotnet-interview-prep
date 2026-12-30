#!/usr/bin/env python3
"""Regenerate the native GitHub dashboard from docs/metrics.md (Python stdlib only).

Run from any directory. The SVGs are ordinary GitHub-rendered images, without JS,
external fonts, or requests. Missing/changed metric fields fail rather than guess.
"""
from pathlib import Path
import re
from html import escape
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/'docs'
OUT=DOCS/'assets/dashboard'
METRICS=(DOCS/'metrics.md').read_text(encoding='utf-8')
BG='#0e121b'; PANEL='#171d29'; BORDER='#283143'; FG='#edf1f7'; MUTED='#a3afbf'
TEAL='#62e1b8'; BLUE='#8eb4ff'; GOLD='#f0bb73'; RED='#f29c9b'; VIOLET='#b8a7ff'
COLORS=[TEAL,BLUE,GOLD,RED]
def clean(s):
    return re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',s).replace('*','').replace('`','').strip()
def rows(section):
    return [list(map(str.strip,l.strip('|').split('|'))) for l in section.splitlines() if l.startswith('| ') and not l.startswith('|---')]
def between(a,b):
    return METRICS.split(a,1)[1].split(b,1)[0]
summary=rows(between('## Сводка','## Состояние блоков'))
def get(prefix):
    return clean(next(r[1] for r in summary if r[0].startswith(prefix)))
def number(prefix):
    return int(re.match(r'\d+',get(prefix)).group())
def dist(prefix):
    s=get(prefix); total=int(re.match(r'\d+',s).group())
    counts=[int(re.search(c+r'(\d+)',s).group(1)) for c in 'SQHN']
    if sum(counts)!=total: raise ValueError(f'Bad S/Q/H/N total: {prefix}')
    return total,counts
def ratio(n,d):
    return n/d*100 if d else 0
def fmt(x):
    return f'{x:.1f}'.rstrip('0').rstrip('.').replace('.',',')
def perc(x):
    return fmt(x)+'%'
S=number('Документированные учебные встречи')
cover=tuple(map(int,re.search(r'(\d+) из (\d+)',get('Охват программы')).groups()))
old=dist('Размеченные контрольные ответы')
new=dist('Новое окно')
cs_n=number('Полные прикладные C# попытки')
cs_ok=int(re.search(r'(\d+) корректн\w* перв\w* сдач',get('Полные прикладные C# попытки')).group(1))
sql_n=number('Новые самостоятельные SQL-попытки')
sql_ok=int(re.search(r'(\d+) корректных полных запросов с первой сдачи',get('Новые самостоятельные SQL-попытки')).group(1))
integration=number('Конкурентный integration-тест')
mock=number('Полное смешанное интервью')
design=number('Развёрнутый system design')
corrected=number('Исправленные C# решения')
topics=[tuple(map(clean,r)) for r in rows(between('## Состояние блоков','## История срезов')) if len(r)==5 and not r[0].startswith('Блок')]
if len(topics)!=cover[1]: raise ValueError('Topic count differs from coverage')
history=[r for r in rows(between('## История срезов','## Ближайшие проверки')) if len(r)==3 and r[0]!='Дата']
def date_label(r):
    m=re.match(r'(\d+)(?:[–-]\d+)? (\w+)',r[0])
    months='января февраля марта апреля мая июня июля августа сентября октября ноября декабря'.split()
    if not m or m[2] not in months:return r[0]
    day=int(m[1])
    if r[0]=='30 декабря' and '29-я встреча' in r[1]:day=29
    return f'{day:02d}.{months.index(m[2])+1:02d}'+(' II' if 'дополнительн' in r[0] else ' I' if 'первая сессия' in r[0] else '')
scores=[]
for r in history:
    txt=clean(' '.join(r[1:]))
    if r[0]=='21 декабря':continue # single Retry answer, not average
    if r[0]=='17 декабря':m=re.search(r'технический средний (\d+(?:,\d+)?)/10',txt)
    elif r[0]=='18 декабря':m=re.search(r'техническая часть\s+(\d+(?:,\d+)?)/10',get('Учебная сессия 18 декабря'))
    else:m=re.search(r'(?:заключительных устных вопросов,|пять устных вопросов|восемь устных вопросов|\d+ устных(?: ответов| вопросов)?|устные вопросы|устно|устные|семь устных|7 устных)\s*[:—,]?\s*(\d+(?:[,.]\d+)?)/10',txt,re.I)
    if m:
        score=float(m[1].replace(',','.'))
        if not 0<=score<=10:raise ValueError('Invalid score')
        scores.append((date_label(r),score))
if not scores:raise ValueError('No documented oral averages')
latest=scores[-1]; latest_session=date_label(history[-1])
level='Middle+ с отдельными Senior-компетенциями' if 'Middle+ с отдельными Senior-компетенциями' in METRICS else 'См. текущий аудит в metrics.md'
ready=get('Готовность к Senior .NET собеседованию').split(':',1)[0]
if len(ready)>64:ready='См. критерии в metrics.md'
def status(level):
    if level=='Хороший':return 'Хороший',TEAL
    if 'Вводный' in level:return 'Изучение',VIOLET
    if 'Базовый' in level or level=='Неравномерный':return 'Пробелы',GOLD
    return 'Средний / средний+',BLUE

class SVG:
    def __init__(self,w,h,title,description):
        self.w=w;self.h=h
        self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
                '<g font-family="Arial, Helvetica, sans-serif">']
        self.rect(0,0,w,h,BG,rx=18)
    def rect(self,x,y,w,h,fill,stroke=None,rx=0):
        self.s.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx}" fill="{fill}"'+(f' stroke="{stroke}"' if stroke else '')+'/>')
    def text(self,x,y,txt,size=19,color=FG,weight=400,anchor='start'):
        self.s.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(txt))}</text>')
    def line(self,x,y,X,Y,color=BORDER):
        self.s.append(f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Y}" stroke="{color}" stroke-width="1"/>')
    def card(self,x,y,w,h):self.rect(x,y,w,h,PANEL,BORDER,16)
    def save(self,name):
        OUT.mkdir(parents=True,exist_ok=True)
        (OUT/name).write_text('\n'.join(self.s+['</g></svg>','']),encoding='utf-8')

# Top cards
v=SVG(1200,270,'Общая картина подготовки',f'{S} сессий; охват {cover[0]} из {cover[1]}; последняя устная оценка {fmt(latest[1])}; самостоятельность {perc(ratio(new[1][0],new[0]))}.')
v.text(24,32,'Последняя учтённая сессия · '+latest_session,17,MUTED)
v.text(24,76,'Прогресс подготовки Senior .NET',36,FG,700)
v.text(24,106,level+' · Готовность: '+ready.lower(),19,MUTED)
cards=[('Сессии',str(S),'Всего документировано',FG),('Охват программы',f'{cover[0]} / {cover[1]}','Затронуто, не закреплено',FG),('Последний устный балл',fmt(latest[1])+' / 10',latest[0]+' · устная часть',TEAL),('Самостоятельные ответы',perc(ratio(new[1][0],new[0])),f'{new[1][0]} из {new[0]} новых контролей',TEAL)]
for i,(label,val,note,col) in enumerate(cards):
    x=24+i*292;v.card(x,127,276,124);v.text(x+15,153,label,17,MUTED);v.text(x+15,199,val,34,col,700);v.text(x+15,230,note,15,MUTED)
v.save('overview.svg')

# Oral scores and answer distributions; no synthetic extrapolation.
v=SVG(1200,385,'Динамика и самостоятельность','Последние устные оценки и распределение S/Q/H/N по двум периодам.')
v.card(16,16,650,353);v.card(680,16,504,353)
v.text(34,47,'Динамика устных оценок',24,FG,700);v.text(34,72,'Последние 8 оценённых устных блоков',17,MUTED)
chart=scores[-8:];x=88;y=105;w=548;h=190
for k in range(5):
    val=k*2.5;yy=y+h-(val/10*h);v.line(x,yy,x+w,yy);v.text(x-12,round(yy+5),fmt(val),14,MUTED,400,'end')
slot=w/len(chart)
for i,(date,score) in enumerate(chart):
    xx=x+i*slot+slot/2;bh=h*score/10
    v.rect(xx-21,y+h-bh,42,bh,TEAL if i==len(chart)-1 else '#6983b9',rx=5)
    v.text(round(xx),round(y+h-bh-8),fmt(score),16,FG,700,'middle')
    v.text(round(xx),318,date,13,MUTED,400,'middle')
v.text(34,347,'Разные выборки вопросов — не процент готовности.',15,MUTED)
v.text(700,47,'Самостоятельность ответов',24,FG,700);v.text(700,72,'Сравнение двух периодов учёта',17,MUTED)
for i,((total,c),label) in enumerate([(old,'23.10 — 17.11'),(new,'С 28.12')]):
    yy=105+i*63
    v.text(700,yy,label+' · '+str(total)+' ответов',15,MUTED)
    v.text(1164,yy,perc(ratio(c[0]+c[1],total))+' S+Q',16,FG,700,'end')
    barx=700
    for j,cnt in enumerate(c):
        ww=464*cnt/total
        if ww:v.rect(barx,yy+11,ww,14,COLORS[j],rx=2)
        barx+=ww
for i,label in enumerate(['Самостоятельно','После уточнения','С подсказкой','Не разобрано']):
    xx=700+(i%2)*236;yy=241+(i//2)*48
    v.rect(xx,yy-12,10,10,COLORS[i],rx=2)
    v.text(xx+17,yy,perc(ratio(new[1][i],new[0])),20,FG,700)
    v.text(xx+17,yy+19,'SQHN'[i]+' · '+label,14,MUTED)
v.text(700,347,'S + Q — без существенной подсказки.',15,MUTED)
v.save('progress.svg')

# Practice and hard requirements.
v=SVG(1200,330,'Практика и критерии готовности',f'C# {cs_ok}/{cs_n}, SQL {sql_ok}/{sql_n}; integration {integration}; полный mock {mock}.')
v.card(16,16,530,298);v.card(560,16,624,298)
v.text(34,49,'Практика',24,FG,700);v.text(34,75,'Корректные решения с первой сдачи',17,MUTED)
for i,(tag,ok,total) in enumerate([('C#',cs_ok,cs_n),('SQL',sql_ok,sql_n)]):
    xx=34+i*246;v.rect(xx,98,232,140,BG,BORDER,12)
    v.text(xx+14,124,tag,20,FG,700);v.text(xx+14,169,f'{ok} / {total}',35,FG,700)
    v.rect(xx+14,183,204,8,BORDER,rx=4)
    if total and ok:v.rect(xx+14,183,204*ok/total,8,TEAL,rx=4)
    v.text(xx+14,216,'Успешные первые сдачи',15,MUTED)
v.text(34,270,f'C# после ревью: {corrected} с подтверждённым запуском.',16,MUTED)
v.text(34,292,'SQL: первая сдача ≠ исправленный запрос.',16,MUTED)
v.text(580,49,'Критерии готовности',24,FG,700)
checks=[('Закрепление всех тем','Не подсчитано',GOLD),('C# — повтор самостоятельной сдачи',f'{cs_ok} корректная' if cs_ok==1 else f'{cs_ok} корректных',BLUE if cs_ok else GOLD),('SQL — первая сдача и PostgreSQL','Проверить запуск' if sql_ok else 'Открыто',GOLD),('Конкурентный integration-тест','См. метрики' if integration else 'Открыто',BLUE if integration else GOLD),('Самостоятельный system design','С подсказками' if design and 'подсказк' in get('Развёрнутый system design') else 'См. метрики' if design else 'Открыто',BLUE if design else GOLD),('Полный смешанный mock',f'{mock} проведено' if mock else 'Открыто',TEAL if mock else GOLD)]
for i,(l,r,c) in enumerate(checks):
    yy=89+i*39;v.text(580,yy,l,18,FG);v.text(1164,yy,r,16,c,700,'end')
    if i<5:v.line(580,yy+13,1164,yy+13)
v.save('practice.svg')

# Topic map — qualitative statuses, no invented numeric skill scores.
v=SVG(1200,592,'Карта тем','Качественные уровни и глубина охвата, включая Applied AI.')
v.card(16,16,1168,560);v.text(34,49,'Карта тем',24,FG,700);v.text(34,74,'Уровень знаний и глубина охвата — разные показатели.',17,MUTED)
counts=Counter(status(t[2])[0] for t in topics)
for i,(k,c) in enumerate([('Хороший',TEAL),('Средний / средний+',BLUE),('Пробелы',GOLD),('Изучение',VIOLET)]):
    xx=34+i*281;v.rect(xx,91,266,34,BG,BORDER,8);v.rect(xx+12,103,10,10,c,rx=2);v.text(xx+30,114,str(counts[k])+' · '+k,16,FG,600)
# Two columns, ten rows to make topic names readable at GitHub's content width.
for i,(name,coverage,lev,_,__) in enumerate(topics):
    col=i//10;row=i%10;xx=34+col*574;yy=140+row*42
    v.rect(xx,yy,558,37,BG,BORDER,7);_,c=status(lev);v.rect(xx+10,yy+13,10,10,c,rx=2)
    v.text(xx+28,yy+24,name,16,FG,600);v.text(xx+384,yy+24,coverage,13,MUTED,400,'end');v.text(xx+542,yy+24,lev,14,c,600,'end')
v.save('topics.svg')

# Compact focus area derives evidence and status from current criteria.
v=SVG(1200,195,'Критичные проверки','Основные незакрытые практические критерии и Applied AI.')
v.card(16,16,1168,163);v.text(34,47,'Что в фокусе',24,FG,700)
focus=[]
# Cycle/session priorities are maintained in metrics.md; use readiness
# criteria as fallback for older versions of the document.
focus_key=next((key for key in ('Фокус ближайшего цикла','Фокус следующего занятия') if any(r[0]==key for r in summary)),None)
if focus_key:
    focus=[tuple(item.strip().split(' — ',1)) for item in get(focus_key).split(';') if item.strip()]
    if any(len(pair)!=2 for pair in focus):raise ValueError('Invalid focus entry')
else:
    if any(t[0]=='Сети и Linux' and status(t[2])[0]=='Пробелы' for t in topics):focus.append(('Сети и Linux','TCP / TLS, диагностика и команды'))
    if not sql_ok:focus.append(('SQL / PostgreSQL','Первая корректная сдача и реальный запуск'))
    if not integration:focus.append(('Async / тестирование','Самостоятельный конкурентный тест'))
    if not mock:focus.append(('System design / mock','Самостоятельное комплексное решение'))
while len(focus)<3:
    focus.append(('Отложенное закрепление','Следующий контроль из очереди'))
focus=focus[:3]
for i,(title,desc) in enumerate(focus):
    xx=34+i*381;v.rect(xx,62,366,74,BG,BORDER,9);v.text(xx+12,88,title,18,FG,700);v.text(xx+12,112,desc,15,MUTED)
v.text(34,159,'Applied AI: отдельный трек; подробности в карте тем и AI-плане.',17,VIOLET)
v.save('focus.svg')

# Markdown renders the visuals inline on github.com. No separate hosting.
images=[('Общая картина','overview.svg'),('Динамика и самостоятельность','progress.svg'),('Практика и готовность','practice.svg'),('Что в фокусе','focus.svg'),('Карта тем','topics.svg')]
links='[Метрики](metrics.md) · [Очередь закрепления](learning-queue.md) · [План](month-plan.md) · [Applied AI](applied-ai-track.md)'
body=['# Прогресс подготовки Senior .NET','',links,'']
for alt,file in images:body += [f'![{alt}](assets/dashboard/{file})','']
body+=['## Подробности по темам (при необходимости)','']
for name,cov,lev,evidence,nextstep in topics:
    body+=['<details>',f'<summary>{escape(name)} — {escape(lev)} · охват: {escape(cov)}</summary>','',f'**Доказательства:** {evidence}','','**Следующий контроль:** '+nextstep,'','</details>','']
body+=['> Источник: `metrics.md`. Охват не равен готовности, оценки устных блоков несопоставимы напрямую между выборками. Applied AI — отдельный учебный трек.','','Обновляется командой `python3 scripts/generate-prep-dashboard.py` после изменения метрик.','']
(DOCS/'dashboard.md').write_text('\n'.join(body),encoding='utf-8')
print(f'Dashboard generated: {S} sessions, coverage {cover[0]}/{cover[1]}, latest {latest}, {len(topics)} topics.')
