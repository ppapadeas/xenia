// Γράφει μία έτοιμη σελίδα για κάθε κτίριο, το sitemap.xml και το robots.txt. Το καλεί το build.py. Θέλει Node, χωρίς πακέτα.
// Εκτέλεση: node prerender.js φάκελος. Με --cards γράφει στην έξοδο το HTML των εικόνων κοινοποίησης, για το og.py
const fs=require('fs'),path=require('path'),vm=require('vm');
const H=__dirname,OUT=path.resolve(process.argv[2]),read=f=>fs.readFileSync(f,'utf8');
const {esc,cap,PAL,SL,ML,PT,art,feat,HR,TL,ktirio}=vm.runInNewContext(read(path.join(H,'ktirio.js'))+';({esc,cap,PAL,SL,ML,PT,art,feat,HR,TL,ktirio})',{URL,encodeURIComponent});
const Z=JSON.parse(read(path.join(OUT,'buildings.json'))),M=JSON.parse(read(path.join(OUT,'meta.json')));
if(process.argv[3]=='--cards'){
 const want=process.argv.slice(4);
 const card=x=>{const c=PAL[x.st],p=feat(x)&&x.ph[0],n=x.name.length;return`<div class="c"><div class="p" style="background:${c[0]}">${p?`<img src="file://${OUT}${p.file}">`:art(x,1).replace('YMax slice','YMax meet').replace('"0 6 ','"5 6 ')}</div><div class="t"><h1 style="font-size:${n>34?38:n>22?46:58}px">${esc(x.name).replace(/χ/g,'<span class="chi">χ</span>')}</h1><p>${esc([x.region,x.y].filter(Boolean).join(', '))}</p>${p?`<small>Φωτογραφία: ${esc(cap(p.credit))}</small>`:''}</div><b>${esc(M.logo)}</b></div>`};
 process.stdout.write(`<!DOCTYPE html><meta charset="utf-8"><style>${read(path.join(H,'site.css')).replace(/url\(\/fonts/g,`url(file://${OUT}/fonts`)}
body{width:1200px;overflow:visible}.c{position:relative;width:1200px;height:630px;overflow:hidden;background:#1d3fa6;color:#fff}.p{position:absolute;inset:0 0 150px}.p img,.p svg{display:block;width:100%;height:100%;object-fit:cover}.t{position:absolute;left:0;right:0;bottom:0;height:150px;padding:0 44px;display:flex;flex-direction:column;justify-content:center;border-top:6px solid #10162e;background:#1d3fa6}.t h1{white-space:nowrap}.t p{margin:10px 0 0;font-size:25px;font-weight:600;line-height:1.2}.t small{position:absolute;right:44px;bottom:18px;font-size:16px;max-width:620px;text-align:right;line-height:1.25}.c>b{position:absolute;left:44px;top:0;background:#f2431d;color:#10162e;font:400 34px/1 "Dela Gothic One";padding:16px 20px 18px}</style>${Z.filter(x=>want.includes(x.id)).map(card).join('')}`);
 return;
}
const T=read(path.join(H,'ktirio.html')),U=M.url;
const fill=(t,o)=>t.replace(/\{\{([A-Z0-9]+)\}\}/g,(_,k)=>{if(!(k in o))throw Error('Λείπει το '+k);return o[k]});
const kind=x=>x.type=='συναφές'?'Συναφές έργο':cap(x.type);
// Περιγραφή για μηχανές αναζήτησης και κοινοποιήσεις, μόνο από στοιχεία της βάσης
const desc=x=>[[kind(x),x.region,x.y].filter(Boolean).join(', '),x.arch&&`${/,| και /.test(x.arch)?'Αρχιτέκτονες':'Αρχιτέκτονας'}: ${x.arch}`,x.st!='U'&&(ML(x)?'Μελέτη που δεν χτίστηκε':`Σήμερα: ${SL(x).toLowerCase()}`)].filter(Boolean).join('. ')+`. ${x.f.history?'Ιστορικό, ':''}${x.ph?'φωτογραφίες, ':''}${x.ll?'θέση':'στοιχεία'} και πηγές.`.replace(/^\. (.)/,(_,c)=>'. '+c.toUpperCase());
const ids=new Set(Z.map(x=>x.id)),bad=[...ids].filter(i=>!/^[a-z0-9-]+$/.test(i)||['photos','fonts','lista','piges','simera','periptera'].includes(i));
if(bad.length)throw Error('Κωδικός που δεν γίνεται διεύθυνση: '+bad);
for(const x of Z){
 const og=`photos/og/${x.id}.jpg`,has=fs.existsSync(path.join(OUT,og)),d=desc(x),page=U.replace(/\/$/,'')+HR(x),img=U+(has?og:'og.jpg'),c=PAL[x.st],ok=x.pos=='ταυτισμένο κτίριο';
 const ld={'@context':'https://schema.org','@type':PT(x)?'Place':'LandmarksOrHistoricalBuildings',name:x.name,description:d,url:page,image:img,...(x.f.alt?{alternateName:x.f.alt.map(e=>e.v)}:{}),address:{'@type':'PostalAddress',addressRegion:x.region,addressCountry:'GR'},...(ok&&x.ll?{geo:{'@type':'GeoCoordinates',latitude:x.ll[0],longitude:x.ll[1]}}:{})};
 fs.mkdirSync(path.join(OUT,x.id),{recursive:true});
 fs.writeFileSync(path.join(OUT,x.id,'index.html'),fill(T,{TITLE:esc(TL(x,M.name)),H1:esc(x.name),DESC:esc(d),PAGE:page,NAME:esc(M.name),LOGO:esc(M.logo),IMG:img,IW:has?1200:1280,IH:has?630:640,ALT:esc(has?x.name:'Αφίσα με ένα κτίριο Ξενία μπροστά σε κόκκινο ήλιο'),BG:c[0],FG:c[1],PER:M.per?'<a href="/#periptera">Περίπτερα</a>':'',LD:JSON.stringify(ld).replace(/</g,'\\u003c'),BODY:ktirio(x,Z,M)}));
}
// Σελίδες κτιρίων που δεν υπάρχουν πια στη βάση
for(const d of fs.readdirSync(OUT,{withFileTypes:true})){const f=path.join(OUT,d.name,'index.html');if(d.isDirectory()&&!ids.has(d.name)&&fs.existsSync(f)&&read(f).includes('<div id="one">')){fs.unlinkSync(f);if(!fs.readdirSync(path.dirname(f)).length)fs.rmdirSync(path.dirname(f))}}
fs.writeFileSync(path.join(OUT,'sitemap.xml'),`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${[U,...Z.map(x=>U.replace(/\/$/,'')+HR(x))].map(u=>`<url><loc>${u}</loc></url>`).join('\n')}\n</urlset>\n`);
fs.writeFileSync(path.join(OUT,'robots.txt'),`User-agent: *\nAllow: /\n\nSitemap: ${U}sitemap.xml\n`);
console.log(Z.length,'σελίδες κτιρίων,',Z.filter(x=>fs.existsSync(path.join(OUT,`photos/og/${x.id}.jpg`))).length,'με δική τους εικόνα κοινοποίησης');
