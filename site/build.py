"""Χτίζει το site από τη βάση. Εκτέλεση: python3 build.py [φάκελος εξόδου]"""
import json,re,sys,math,pathlib,collections,html,shutil,subprocess
H=pathlib.Path(__file__).resolve().parent
DB=json.loads((H.parent/'xenia-db'/'xenia.json').read_text()) if (H.parent/'xenia-db').exists() else json.load(open('/mnt/project-files/xenia-db/xenia.json'))
OUT=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else H
W,Hh=836,724
SEA=set('andros argostoli volos zakynthos heraklion karteros thasos-alkyon makryammos igoumenitsa corfu-kanoni kos kythnos lefkada methoni mykonos-leto mykonos mytilene nafpaktos amphitryon akronafplia nafplia-palace ouranoupoli paliouri parga paros patmos poros pylos rethymno samos samothrace sifnos skiathos skopelos skyros spetses syros chania chios itea platamonas evripos kastellorizo lagonissi corfu-palace bourtzi achilleion helios-anavyssos helios-perea helios-kokkini-hani mornos mesolongi kastoria hydra hydra-hydra palaiokastritsa p-aigio p-antirrio p-rio p-aidipsos p-eretria p-sounio p-sounio-palaio p-megali-ammos p-mytilini p-perissa p-lindos p-xylokastro p-porto-lagos p-methana p-mikri-mantineia p-kanoni p-agia-roumeli delos-xenonas'.split())
MT=set('andritsaina arachova vytina delphi karpenisi kastania naousa portaria tsagkarada ypati florina kalentzi mystras psychro mont-parnes parnitha stageira kalambaka epidaurus mycenae chania-piliou parnitha-pavilion osios-loukas p-zireia p-koziakas p-omalos p-agia-triada p-ymittos p-idaio p-zoniana p-vasses p-prousos epidaurus-xenones pileus'.split())
def people(v): return [p for p in (' '.join(p.split()) for p in re.split(r',| και ',re.sub(r'\(.*?\)','',v.split(' με ')[0]))) if p and p not in('ως ιδιώτης','Συνεργάτες')]
def parts(v): return [p.split()[-1] for p in people(v)]
def key(f,v): return '|'.join(sorted(parts(v))) + ('+' + v.split(' με ')[1] if ' με ' in v else '') if f=='architect' else v
# Το όνομα γράφεται πάντα έτσι, όπως κι αν είναι στη βάση
DB=json.loads(re.sub(r'Π\. Παπαδέα, αρχιτέκτονα μηχανικού|Pierros Papadeas(?: M\.Arch NTU[AS])?','Π. Παπαδέας',json.dumps(DB,ensure_ascii=False)))  # η πλήρης μορφή μόνο στο υποσέλιδο
# Τα κληροδοτήματα γράφονται χωρίς το όνομα του διαθέτη, γιατί είναι όνομα φυσικού προσώπου
DB=json.loads(re.sub(r'([Κκ]ληροδ(?:ότημα|οτήματος|οτήματα|οτημάτων))(?: (?:[Α-ΩΆΈΉΊΌΎΏ]\.|[Α-ΩΆΈΉΊΌΎΏ][α-ωάέήίόύώϊϋΐΰ]+))+',r'\1',json.dumps(DB,ensure_ascii=False)))
# Η ίδια επιφύλαξη για το φυλλάδιο του 1966 γράφεται μία φορά στην ενότητα «Λειτουργία το 1966»
for b in DB['buildings']:
    seen=set()
    for f in ('eot_cat','mgmt66','season66','price66'):
        for c in b['fields'].get(f,[]):
            m=re.search(r'Πιθανή ταύτιση:.*',c.get('note',''))
            if m and m[0] in seen: c['note']=c['note'].replace(m[0],'').strip()
            elif m: seen.add(m[0])
# Πεδία που περιμένουν έγκριση πριν δημοσιευτούν. Άδειο σύνολο σημαίνει ότι δημοσιεύονται όλα
HOLD=set()
# Τα περίπτερα είναι χωριστή κατηγορία: δεν μετρούν στα Ξενία και έχουν δική τους σελίδα
# Με "periptera": false στο site.json δεν φαίνονται όσα έχουν id με p- και δεν έχουν θέση
FULL=json.loads((H/'site.json').read_text()).get('periptera',False)
PAV=[b for b in DB.get('pavilions',[]) if FULL or b['lat'] or not b['id'].startswith('p-')]
PV={b['id'] for b in PAV}
ALL=DB['buildings']+PAV
DB['fields']=[f for f in DB['fields'] if f['key'] not in HOLD]
for b in ALL:
    for k in HOLD: b['fields'].pop(k,None)
if 'owner_now' in HOLD:
    for f in DB['fields']:
        if f['key']=='owner': f['label']='Ιδιοκτησία'
# Η ημερομηνία του κτηματολογικού φύλλου φαίνεται στη σημείωση
for b in ALL:
    for c in b['fields'].get('owner_now',[]):
        y,m,d=c['as_of'].split('-');c['note']=f"{c.get('note','').rstrip('. ')}. Φύλλο της {int(d)}/{int(m)}/{y}"
# Ο κατάλογος M12 δίνει την ίδια σελίδα παντού: γράφεται μία φορά, στον τίτλο της πηγής. Το (;) του γίνεται λέξη
UNSURE='(πιθανώς)';PG=re.compile(r'Κατάλογος έργων(?: χωρίς κλίνες)?, σ\. [\d-]+(?:, αρ\. [^\d.]*\d+)?[. ;,]*')
for b in ALL:
    for f,cl in b['fields'].items():
        for c in cl:
            if c.get('source')=='M12' and PG.match(c.get('note','')): c['note']=PG.sub('',c['note'],count=1)
            # Στις σελίδες δεν γράφουμε για τη δική μας διαδικασία
            if 'αντιστοίχιση' in c.get('note',''): c['note']=c['note'].replace('θέλει έλεγχο','δεν είναι βέβαιη')
            if 'θέλει έλεγχο' in c.get('note',''): c['note']=re.sub(r',? ?(?:άρα )?[^.,]*θέλει έλεγχο','',c['note'])
            if 'δεν έχει ελεγχθεί σε αεροφωτογραφία' in c.get('note',''): c['note']=re.sub(r'(?:^|(?<=\. ))[^.]*δεν έχει ελεγχθεί σε αεροφωτογραφία\.?','',c['note']).strip('. ')
            if 'όχι από περίγραμμα κτιρίου' in c.get('note',''): c['note']=re.sub(r'(?:^|(?<=\. ))[^.]*όχι από περίγραμμα κτιρίου\.?','',c['note']).strip()
            if 'διορθώθηκε στις' in c.get('note',''): c['note']=re.sub(r', διορθώθηκε στις [\d/.]*\d','',c['note'])
            if 'Δεν βρέθηκε επίσημο έγγραφο' in c.get('note',''): c['note']=c['note'].replace('Δεν βρέθηκε επίσημο έγγραφο','').strip('. ')
            if 'που επιβεβαίωσε ο μηχανικός' in c.get('note',''): c['note']=re.sub(r'(?:^|(?<=\. ))[^.]*που επιβεβαίωσε ο μηχανικός\.?','',c['note']).strip('. ')
            if 'μηχανικ' in c.get('note',''): c['note']=re.sub(r'(?:Ταύτιση επιβεβαιωμένη από μηχανικό|Ο έλεγχος μηχανικού)(?:, \d+\.\d+\.\d+|[^.]*)\.?\s*','',c['note'])
            if f in('year','history') and c.get('source')=='M12': c['value']=c['value'].replace('(;)',UNSURE)
            if f in('architect','collab','super','engineer','contractor','artist'):
                if '(;)' in c['value'] and c.get('note'): c['note']=c['note'].replace('Το ερωτηματικό είναι της πηγής','').strip('. ')
                c['value']=c['value'].replace('(;)',UNSURE).replace(', ως ιδιώτης','')
if 'M12' in DB['sources']: DB['sources']['M12']['title']+=', σ. 253-262 και 263-266'
COVER=json.loads((H/'site.json').read_text()).get('cover',{})   # κύρια εικόνα, όταν δεν είναι η πρώτη
# Ονόματα ιδιωτών συλλεκτών δεν δημοσιεύονται
for b in ALL:
    for m in b['media']:
        m['kind']=re.sub(r'\s*\((?:Χωρίς βέλος βορρά|Κάτοψη δώματος)[^)]*\)','',m['kind'])  # σημειώσεις εργασίας
        if m.get('holder','').startswith('Ιδιωτική συλλογή'): m['holder']='Ιδιωτική συλλογή'
PH=json.loads((H/'photos.json').read_text())
out=[];names=collections.defaultdict(list)
for b in ALL:
    F={}
    for f,cl in b['fields'].items():
        g={}
        for c in cl:
            k=(key(f,c['value']),c.get('note','') if f in('history','status') else '')
            e=g.setdefault(k,{'v':c['value'],'s':[],'n':[],'w':0})
            if f=='architect' and (UNSURE in e['v'],-len(e['v']))>(UNSURE in c['value'],-len(c['value'])): e['v']=c['value']   # το βέβαιο πριν από το πιθανό, μετά το πληρέστερο
            if c.get('source') and c['source'] not in e['s']: e['s'].append(c['source'])
            if c.get('note') and c['note'] not in e['n'] and not (c.get('source') and c['note'].startswith('Πηγές εγγραφής')): e['n'].append(c['note'])
            if c.get('category'): e['c']=c['category']
            if c['check'] in('χωρίς αντιστοίχιση σε πηγή','πρώτη καταγραφή'): e['w']=1
            if f=='coords': e['k']=c['check']
            if f=='kaek' and c['check']=='πιθανή ταύτιση': e['p']=1
            if c['check']=='έλεγχος μηχανικού': e['ok']=1
        for e in g.values():
            if e.get('ok') and f=='kaek':   # ο έλεγχος του μηχανικού υπερισχύει
                e.pop('p',None)
                e['n']=[m for m in (re.sub(r',? ?(?:η|Η) θέση είναι πιθανή\.?','',n) for n in e['n']) if m]
        if f=='kaek' and g and not any('KTX' in e['s'] for e in g.values()): next(iter(g.values()))['s'].append('KTX')   # υποχρεωτική αναφορά όπου φαίνεται ΚΑΕΚ
        F[f]=list(g.values())
    # Έτος στον τίτλο και στον χάρτη: αυτό που δίνουν οι περισσότερες πηγές, στην ισοψηφία το παλαιότερο
    yr=lambda fs:collections.Counter(y for f in fs for c in b['fields'].get(f,[]) if 'δεκαετ' not in c['value'] for y in {int(y) for y in re.findall(r'\b19[5-7]\d\b',re.sub(r'(?i)πριν από το \d{4}','',c['value']))})
    vy=yr(('year','d_design','d_build','d_open')) or yr(('d_renov',));y0=min(vy,key=lambda y:(-vy[y],y)) if vy else 0
    A=F.get('architect',[]); sur=sorted({p for a in A for p in parts(a['v'])})
    for a in A:
        for p in people(a['v']): names[p.split()[-1]].append(p)
    main=max(A,key=lambda a:len(a['s']))['v'] if A else ''
    o=dict(id=b['id'],name=b['name'],region=b['region'],type=b['type'],st=b['status_key'],y=y0,arch=main,sur=sur,set='s' if b['id'] in SEA else 'm' if b['id'] in MT else 'p',pos=b['position_check'],f=F,m=[{k:v for k,v in m.items() if v} for m in b['media']])
    if b.get('confirmed'): o['ok']=1
    for k,v in (('us','use_now'),('fz','phase_now'),('ow','owner_kind')):
        if b.get(v): o[k]=b[v]
    if b['id'] in PV: o['pv']=1
    if PH.get(b['id']):
        small=lambda p,d:re.sub(r'^photos/(.+)\.\w+$',rf'/photos/{d}/\1.webp',p)
        o['ph']=[{**p,'file':small(p['file'],'m'),'s':small(p['file'],'s')} for p in PH[b['id']]]
        for p in o['ph']:
            if p.get('shows','').startswith('Σελίδα περιοδικού'): p['pg']=1
        o['ph'].sort(key=lambda p:(p.get('pg',0),p['file']!=f"/photos/m/{COVER.get(b['id'])}.webp"))
    if b['lat']:
        o['ll']=[b['lat'],b['lon']]
        o['xy']=[round((b['lon']-19.25)*math.cos(math.radians(38.3))*1e4/W,2),round((41.9-b['lat'])*1e4/Hh,2)]
    out.append(o)
strip=re.compile(r'^(Ξενία|Ξενοδοχείο|Ξενώνας|Περίπτερο|Οδικός σταθμός) (?=\S)')
import unicodedata
norm=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
out.sort(key=lambda o:norm(strip.sub('',o['name'])))
(OUT/'buildings.json').write_text('[\n'+',\n'.join(json.dumps(o,ensure_ascii=False,separators=(',',':')) for o in out)+'\n]\n')
cnt=collections.Counter(s for p in names for s in {p})
nb=collections.Counter(s for o in out if 'pv' not in o for s in o['sur'])
arch=sorted(((max(names[s],key=len),s,n) for s,n in nb.items() if n>1 and s!='ΕΟΤ'),key=lambda t:(-t[2],t[1]))
use=collections.Counter(s for b in ALL for s in {c.get('source') for cl in b['fields'].values() for c in cl}|{m.get('source') for m in b['media']} if s)
cited=lambda L:{c.get('source') for b in L for cl in b['fields'].values() for c in cl}|{m.get('source') for b in L for m in b['media']}
OFF=cited(DB.get('pavilions',[]))-cited(ALL)   # πηγές μόνο για όσα περίπτερα δεν φαίνονται
site=json.loads((H/'site.json').read_text())
meta=dict(name=site['name'],logo=site['logo'],per=FULL,updated=DB['updated'],fields=DB['fields'],sources={k:{**v,'n':use[k]} for k,v in DB['sources'].items() if k not in OFF},bib=DB['bibliography'],arch=arch,coast=json.loads((H/'coast.json').read_text()),url=site['url'],issues=site.get('issues',''))
(OUT/'meta.json').write_text(json.dumps(meta,ensure_ascii=False,indent=0))
page=(H/'template.html').read_text().replace('<!--ART-->',(H/'art.svg').read_text())
canon=f'<link rel="canonical" href="{site["url"]}">' if site['url'] else ''
for k,v in {'{{NAME}}':site['name'],'{{N}}':str(len(out)-len(PV)),'{{LOGO}}':site['logo'],'{{URL}}':site['url'],'{{CANONICAL}}':canon,'{{IDS}}':json.dumps([o['id'] for o in out],separators=(',',':')),'{{LINKS}}':''.join(f'<li><a href="/{o["id"]}/">{html.escape(o["name"])}</a></li>' for o in out)}.items(): page=page.replace(k,v)
(OUT/'index.html').write_text(page)
if OUT!=H:
    for f in ('site.css','app.js','ktirio.js'): shutil.copyfile(H/f,OUT/f)
print(len(out)-len(PV),'Ξενία',len(PV),'περίπτερα',arch[:4],DB['updated'])
sys.path.insert(0,str(H));import export
print(export.write(OUT,out,site['name'],site['url'],DB['updated']),'θέσεις στα xenia.csv, xenia.kml, xenia.geojson')
subprocess.run(['node',str(H/'prerender.js'),str(OUT)],check=True)   # μία έτοιμη σελίδα για κάθε κτίριο
