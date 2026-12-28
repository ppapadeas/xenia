"""Οι θέσεις όλων των κτιρίων σε CSV, KML και GeoJSON. Το καλεί το build.py σε κάθε χτίσιμο."""
import csv,io,json
from xml.sax.saxutils import escape
KEYS=[('id','Κωδικός'),('name','Όνομα'),('category','Κατηγορία'),('type','Τύπος'),('region','Περιοχή'),('address','Διεύθυνση ή θέση'),('lat','Γεωγραφικό πλάτος (WGS84)'),('lon','Γεωγραφικό μήκος (WGS84)'),('position','Ακρίβεια θέσης'),('year','Έτος'),('architect','Αρχιτέκτονας'),('status','Κατάσταση σήμερα'),('kaek','ΚΑΕΚ'),('url','Σελίδα')]
STATUS={'H':'Λειτουργεί ως ξενοδοχείο','A':'Άλλη χρήση','P':'Σε έργα, μίσθωση ή σχεδιασμό','C':'Κλειστό ή εγκαταλελειμμένο','D':'Κατεδαφισμένο ή βυθισμένο','U':'Δεν επιβεβαιώθηκε'}
COLOR={'H':'1747c9','A':'8cc9e8','P':'ffc21a','C':'f2431d','D':'10162e','U':'8c94ad'}
def rows(out,url):
    for o in out:
        if 'll' not in o: continue
        first=lambda f:next((c['v'] for c in o['f'].get(f,[])),'')
        yield o['st'],dict(id=o['id'],name=o['name'],category='Περίπτερο' if 'pv' in o else 'Ξενία',type=o['type'],region=o['region'],address=first('address'),lat=o['ll'][0],lon=o['ll'][1],
            position='επιβεβαιωμένη' if o['pos']=='ταυτισμένο κτίριο' else 'κατά προσέγγιση',year=o['y'] or None,architect=o['arch'],
            status='Δεν φαίνεται να χτίστηκε' if o.get('us')=='δεν χτίστηκε' else STATUS[o['st']],
            kaek=', '.join(c['v'] for c in o['f'].get('kaek',[]) if not c.get('p')),url=f"{url}#{o['id']}")
def write(folder,out,name,url,updated):
    R=list(rows(out,url));y,m,d=updated.split('-');day=f'{int(d)}/{int(m)}/{y}'
    note=f'{name}, {url}. Ενημέρωση: {day}. Επιμέλεια: Π. Παπαδέας. Περιέχει δεδομένα © συνεισφερόντων OpenStreetMap, ODbL. Για τα ΚΑΕΚ, πηγή δεδομένων: Ν.Π.Δ.Δ. ΕΛΛΗΝΙΚΟ ΚΤΗΜΑΤΟΛΟΓΙΟ.'
    f=io.StringIO();w=csv.DictWriter(f,[k for k,_ in KEYS]+['source'],lineterminator='\r\n');w.writeheader()
    for _,r in R: w.writerow({**r,'source':note})
    (folder/'xenia.csv').write_bytes(f.getvalue().encode('utf-8-sig'))   # το BOM για να ανοίγουν σωστά τα ελληνικά στα λογιστικά φύλλα
    G={'type':'FeatureCollection','name':name,'attribution':note,'features':[{'type':'Feature','id':r['id'],'geometry':{'type':'Point','coordinates':[r['lon'],r['lat']]},'properties':{k:v for k,v in r.items() if k not in('lat','lon')}} for _,r in R]}
    (folder/'xenia.geojson').write_text(json.dumps(G,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
    x=lambda s:escape(str(s),{'"':'&quot;'});L=['<?xml version="1.0" encoding="UTF-8"?>','<kml xmlns="http://www.opengis.net/kml/2.2"><Document>',f'<name>{x(name)}</name><description>{x(note)}</description>']
    for k,c in COLOR.items(): L.append(f'<Style id="{k}"><IconStyle><color>ff{c[4:]}{c[2:4]}{c[:2]}</color><scale>1.1</scale><Icon><href>https://maps.google.com/mapfiles/kml/paddle/wht-blank.png</href></Icon><hotSpot x="0.5" y="0" xunits="fraction" yunits="fraction"/></IconStyle></Style>')
    for cat,title in (('Ξενία','Ξενία'),('Περίπτερο','Τουριστικά περίπτερα')):
        P=[(s,r) for s,r in R if r['category']==cat]
        if not P: continue
        L.append(f'<Folder><name>{title}</name>')
        for s,r in P:
            nm=('Περίπτερο: ' if cat=='Περίπτερο' and 'ερίπτερο' not in r['name'] else '')+r['name']+(' (κατά προσέγγιση)' if r['position']=='κατά προσέγγιση' else '')
            data=''.join(f'<Data name="{k}"><displayName>{x(t)}</displayName><value>{x(r[k])}</value></Data>' for k,t in KEYS if k not in('name','lat','lon') and r[k])
            L.append(f'<Placemark id="{x(r["id"])}"><name>{x(nm)}</name><styleUrl>#{s}</styleUrl><ExtendedData>{data}</ExtendedData><Point><coordinates>{r["lon"]},{r["lat"]},0</coordinates></Point></Placemark>')
        L.append('</Folder>')
    L.append('</Document></kml>\n');(folder/'xenia.kml').write_text('\n'.join(L),encoding='utf-8')
    return len(R)
