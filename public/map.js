// Ο χάρτης της αρχικής: ακτογραμμή, δρόμοι και οικισμοί που φαίνονται σταδιακά, ομάδες κτιρίων.
// Συντεταγμένες χάρτη: X=(lon-19.25)*cos(38.3°)*1000, Y=(41.9-lat)*1000
class XMap{
 constructor(el,o){this.el=el;this.o=o;this.cv=el.appendChild(document.createElement('canvas'));this.c=this.cv.getContext('2d');this.v={x:4000,y:3600,k:.1};this.items=[];this.mk=new Map;this.calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
  this.tip=el.appendChild(Object.assign(document.createElement('div'),{className:'tip',hidden:true}));
  const pts=new Map;let mv=0,last=0,vel=[0,0];
  el.addEventListener('pointerdown',e=>{if(e.button)return;pts.set(e.pointerId,[e.clientX,e.clientY]);if(pts.size==1)mv=0;vel=[0,0];this.stop()});
  addEventListener('pointermove',e=>{const p=pts.get(e.pointerId);if(!p)return;const n=[e.clientX,e.clientY],k=this.v.k;
   if(pts.size==1){const dx=n[0]-p[0],dy=n[1]-p[1];if(this.py&&e.pointerType=='touch'&&mv<=5&&Math.abs(dy)>=Math.abs(dx))return;mv+=Math.abs(dx)+Math.abs(dy);if(mv>5){el.classList.add('drag');this.v.x-=dx/k;this.v.y-=dy/k;vel=[dx,dy];last=performance.now()}}
   else{const o=[...pts].find(([i])=>i!=e.pointerId)[1],a=Math.hypot(p[0]-o[0],p[1]-o[1]),b=Math.hypot(n[0]-o[0],n[1]-o[1]),r=el.getBoundingClientRect();mv=9;this.v.x-=(n[0]-p[0])/2/k;this.v.y-=(n[1]-p[1])/2/k;this.at((n[0]+o[0])/2-r.left,(n[1]+o[1])/2-r.top,b/(a||1))}
   pts.set(e.pointerId,n);this.draw()});
  const up=e=>{if(!pts.delete(e.pointerId))return;el.classList.remove('drag');this.moved=mv>5;if(!pts.size&&mv>5&&e.type=='pointerup'&&!this.calm&&performance.now()-last<60){const f=()=>{vel=vel.map(v=>v*.92);this.v.x-=vel[0]/this.v.k;this.v.y-=vel[1]/this.v.k;this.draw();if(Math.hypot(...vel)>.4)this.raf=requestAnimationFrame(f)};this.raf=requestAnimationFrame(f)}};
  addEventListener('pointerup',up);addEventListener('pointercancel',up);
  el.addEventListener('wheel',e=>{e.preventDefault();this.stop();const r=el.getBoundingClientRect();this.at(e.clientX-r.left,e.clientY-r.top,Math.exp(-e.deltaY*(e.deltaMode?.05:.0016)));this.draw()},{passive:false});
  el.addEventListener('dblclick',e=>{if(e.target.closest('.mk'))return;const r=el.getBoundingClientRect(),p=this.inv(e.clientX-r.left,e.clientY-r.top);this.fly(...p,this.v.k*2.2)});
  el.addEventListener('keydown',e=>{const m={ArrowLeft:[-90,0],ArrowRight:[90,0],ArrowUp:[0,-90],ArrowDown:[0,90]}[e.key];if(m){e.preventDefault();this.stop();this.v.x+=m[0]/this.v.k;this.v.y+=m[1]/this.v.k;this.draw()}else if('+=-'.includes(e.key))this.by(e.key=='-'?.6:1.7)});
  el.addEventListener('click',e=>{if(this.moved){this.moved=false;return}this.hover();const b=e.target.closest('.mk');if(!b)return o.pick(null);if(b.g.length==1)o.pick(b.g[0]);else this.fit(b.g.map(x=>x.w),.75)});
  const h=e=>{const b=e.target.closest?.('.mk');if(b&&(e.pointerType=='mouse'||e.type=='focusin'&&b.matches(':focus-visible')))this.hover(b.g)};el.addEventListener('pointerover',h);el.addEventListener('focusin',h);el.addEventListener('pointerout',()=>this.hover());el.addEventListener('focusout',()=>this.hover());
  new ResizeObserver(()=>{const w=el.clientWidth,h=el.clientHeight,r=Math.min(2,devicePixelRatio||1);if(!w||w==this.w&&h==this.h)return;const f=!this.w;this.w=w;this.h=h;this.r=r;this.cv.width=w*r;this.cv.height=h*r;if(f||this.full)this.home(0);this.draw()}).observe(el);
  document.fonts?.ready.then(()=>this.draw())}
 land(g){const path=(rs,f=(p,r)=>{p.moveTo(r[0],r[1]);for(let i=2;i<r.length;i+=2)p.lineTo(r[i],r[i+1]);p.closePath()})=>{const p=new Path2D;rs.forEach(r=>f(p,r));return p};
  // οι γραμμές του νερού σταματούν εκεί που κόβεται ο χάρτης
  const rip=q=>{const xs=q.flatMap(r=>r.filter((_,i)=>!(i%2))),ys=q.flatMap(r=>r.filter((_,i)=>i%2)),m=(a,f)=>a.reduce((x,y)=>f(x,y)),B=[m(xs,Math.min)+4,m(xs,Math.max)-4,m(ys,Math.min)+4,m(ys,Math.max)-4],e=(x,y)=>x<B[0]||x>B[1]||y<B[2]||y>B[3];
   return path(q,(p,r)=>{const n=r.length;p.moveTo(r[0],r[1]);for(let i=2;i<=n;i+=2){const x=r[i%n],y=r[i%n+1],a=r[i-2],b=r[i-1];e(x,y)&&e(a,b)||Math.hypot(x-a,y-b)>900||Math.min(Math.abs(x-a),Math.abs(y-b))<2&&Math.hypot(x-a,y-b)>150?p.moveTo(x,y):p.lineTo(x,y)}})};
  this.G={gr:path(g.gr),ot:path(g.ot),rip:g.rip.map(rip)};this.draw()}
 base(b){const C=400;this.R=b.r.map(ws=>{const m=new Map;for(const w of ws){let x=w[0]/10,y=w[1]/10,p,k;for(let i=2;i<w.length;i+=2){const q=(x/C|0)+','+(y/C|0);if(q!=k){k=q;if(!m.has(k))m.set(k,new Path2D);p=m.get(k);p.moveTo(x,y)}x+=w[i]/10;y+=w[i+1]/10;p.lineTo(x,y)}}return m});this.C=C;
  this.P=b.p.map(([t,x,y,n])=>({t,x:x/10,y:y/10,n}));this.draw()}
 // Όταν φαίνεται όλη η Ελλάδα, το κατακόρυφο σύρσιμο με το δάχτυλο κυλά τη σελίδα. Με μεγέθυνση, μετακινεί τον χάρτη
 over(y){if(y!==this.py){this.py=y;this.el.style.touchAction=y?'pan-y':''}}
 stop(){cancelAnimationFrame(this.raf);this.full=false}
 at(px,py,f){const v=this.v,k=Math.max(this.kmin*.8,Math.min(5,v.k*f)),p=this.inv(px,py);v.k=k;v.x=p[0]-(px-this.w/2)/k;v.y=p[1]-(py-this.h/2)/k}
 by(f){this.fly(this.v.x,this.v.y,Math.max(this.kmin*.8,this.v.k*f),350)}
 inv(px,py){return[this.v.x+(px-this.w/2)/this.v.k,this.v.y+(py-this.h/2)/this.v.k]}
 scr(w){return[(w[0]-this.v.x)*this.v.k+this.w/2,(w[1]-this.v.y)*this.v.k+this.h/2]}
 fit(ws,max){const p=this.o.pad(this.w,this.h),xs=ws.map(w=>w[0]),ys=ws.map(w=>w[1]),a=Math.min(...xs),b=Math.max(...xs),c=Math.min(...ys),d=Math.max(...ys),k=Math.max(this.v.k*1.25,.92*Math.min(max,(this.w-p[1]-p[3])/(b-a+1),(this.h-p[0]-p[2])/(d-c+1)));this.fly((a+b)/2+(p[1]-p[3])/2/k,(c+d)/2+(p[2]-p[0])/2/k,k)}
 home(t=700){const p=this.o.pad(this.w,this.h),k=this.kmin=Math.min((this.w-p[1]-p[3])/7800,(this.h-p[0]-p[2])/7090);this.fly(4050+(p[1]-p[3])/2/k,3600+(p[2]-p[0])/2/k,k,t);this.full=true}
 fly(x,y,k,t=800){this.stop();k=Math.min(5,k);const a={...this.v};if(this.calm||!t){this.v={x,y,k};this.draw();return}
  const s=performance.now(),dip=Math.min(1.1,Math.hypot(x-a.x,y-a.y)*Math.min(a.k,k)/this.w*.7),f=n=>{const u=Math.max(0,Math.min(1,(n-s)/t)),e=u<.5?4*u*u*u:1-(2-2*u)**3/2;this.v={k:a.k*(k/a.k)**e*Math.exp(-dip*Math.sin(Math.PI*u)),x:a.x+(x-a.x)*e,y:a.y+(y-a.y)*e};this.draw();if(u<1)this.raf=requestAnimationFrame(f)};this.raf=requestAnimationFrame(f)}
 set(items,on){this.items=items;this.on=on;this.draw()}
 hover(g){this.tip.hidden=!g;if(!g)return;const one=g.length==1,p=this.scr(one?g[0].w:g.c),q=one&&g[0].off||[0,0];this.tip.textContent=one?g[0].name:`${g.length} κτίρια`;this.tip.style.transform=`translate(${Math.max(110,Math.min(this.w-110,p[0]+q[0]))}px,${p[1]+q[1]}px)`}
 draw(){if(!this.w||!this.G||this.q)return;this.q=requestAnimationFrame(()=>{this.q=0;this.paint()})}
 paint(){const{c,v,r,w,h,o,G}=this,k=v.k*r,fade=(a,b)=>Math.max(0,Math.min(1,(v.k-a)/(b-a)));
  c.setTransform(1,0,0,1,0,0);c.fillStyle='#1d3fa6';c.fillRect(0,0,w*r,h*r);
  const s=this.scr([900,6300]);c.fillStyle='#f2431d';c.beginPath();c.arc(s[0]*r,s[1]*r,1150*k,0,7);c.fill();
  c.setTransform(k,0,0,k,(w/2-v.x*v.k)*r,(h/2-v.y*v.k)*r);c.lineJoin=c.lineCap='round';
  ['#5a7be0','#3f62cd','#3053bb'].forEach((q,i)=>{c.strokeStyle=q;c.lineWidth=1.3*r/k;c.stroke(G.rip[i])});
  c.fillStyle='#3458c4';c.fill(G.ot);c.save();c.translate(5*r/k,6*r/k);c.fillStyle='#142c78';c.fill(G.gr);c.restore();c.fillStyle='#fff';c.fill(G.gr);c.strokeStyle='#10162e';c.lineWidth=r/k;c.stroke(G.gr);
  if(this.R){const a=this.inv(0,0),b=this.inv(w,h),C=this.C;[[.42,.7,'#d3d9e8',1],[.18,.32,'#c3cbdf',1.5],[Math.min(.07,this.kmin*.6),Math.min(.14,this.kmin*1.5),'#aeb9d4',2]].forEach(([f0,f1,col,lw],i)=>{const al=fade(f0,f1);if(!al)return;c.globalAlpha=al;c.strokeStyle=col;c.lineWidth=lw*(1+fade(.8,3))*r/k;for(let x=(a[0]/C|0)-1;x<=b[0]/C;x++)for(let y=(a[1]/C|0)-1;y<=b[1]/C;y++){const p=this.R[2-i].get(x+','+y);if(p)c.stroke(p)}});c.globalAlpha=1}
  // κτίρια: ομάδες στο μακρινό ζουμ, ένα ένα στο κοντινό
  const L=[],free=v.k>.9,R=30;for(const x of this.items){const p=this.scr(x.w);x.off=null;if(p[0]<-120||p[1]<-120||p[0]>w+120||p[1]>h+140)continue;if(x!==this.on){const g=L.find(g=>!g.on&&Math.hypot(g.p[0]-p[0],g.p[1]-p[1])<(free?40:R));if(g){g.push(x);const n=g.length;g.p=[g.p[0]+(p[0]-g.p[0])/n,g.p[1]+(p[1]-g.p[1])/n];g.c=this.inv(...g.p);continue}}const g=[x];g.p=p;g.c=x.w;g.on=x===this.on;L.push(g)}
  const out=[];for(const g of L){if(g.length>1&&free)g.forEach((x,i)=>{const q=[x],n=g.length;x.off=[(i-(n-1)/2)*100,0];q.p=[g.p[0]+x.off[0],g.p[1]];x.off=[q.p[0]-this.scr(x.w)[0],q.p[1]-this.scr(x.w)[1]];out.push(q)});else out.push(g)}
  const used=new Set,tiles=v.k>.5,boxes=[];for(const g of out){const x=g[0],n=g.length,big=n==1&&tiles,id=n>1?'+'+g.map(q=>q.id):x.id+big;let b=this.mk.get(id);
   if(!b){b=document.createElement('button');b.className='mk';b.type='button';b.setAttribute('aria-label',n>1?`${n} κτίρια, μεγέθυνση`:x.name);b.innerHTML=n>1?o.group(g):o.mark(x,big);this.el.appendChild(b);this.mk.set(id,b)}
   b.g=g;b.style.transform=`translate(${g.p[0].toFixed(1)}px,${g.p[1].toFixed(1)}px)`;b.style.zIndex=x===this.on?800:Math.max(1,Math.round(g.p[1]/3));b.classList.toggle('on',x===this.on);used.add(id);boxes.push(big?[g.p[0]-48,g.p[1]-122,g.p[0]+48,g.p[1]+4]:[g.p[0]-16,g.p[1]-16,g.p[0]+16,g.p[1]+16])}
  for(const[i,b]of this.mk)if(!used.has(i)){b.remove();this.mk.delete(i)}
  if(this.P){c.setTransform(r,0,0,r,0,0);c.textBaseline='middle';const T=[[Math.min(.11,this.kmin*1.4),Math.min(.16,this.kmin*2),600,15,.78],[.2,.3,600,14,.6],[.34,.5,500,14,.66],[1.1,1.6,400,13,.5],[1.8,2.4,400,12,.55],[1.2,1.8,400,12,.5]],al=T.map(t=>fade(t[0],t[1])),names=new Set;let n=0;
   for(const p of this.P){if(!al[p.t])continue;const X=(p.x-v.x)*v.k+w/2,Y=(p.y-v.y)*v.k+h/2;if(X<-20||Y<0||X>w||Y>h||names.has(p.n))continue;const t=T[p.t],isl=p.t==1||p.t==4;c.font=`${t[2]} ${t[3]}px Geologica,"Noto Sans",sans-serif`;const m=p.m??=c.measureText(p.n).width,x0=isl?X-m/2:X+7,u=p.t==3?16:4,B=[x0-u,Y-9-u/2,x0+m+u,Y+9+u/2];if(boxes.some(b=>b[0]<B[2]&&b[2]>B[0]&&b[1]<B[3]&&b[3]>B[1]))continue;boxes.push(B);names.add(p.n);
    const kb=Math.round(v.k*12);if(p.k!=kb){p.k=kb;c.setTransform(1,0,0,1,0,0);const on=x=>c.isPointInPath(G.gr,p.x+(x-X)/v.k,p.y);p.sea=!(on(x0)&&on(x0+m));c.setTransform(r,0,0,r,0,0)}const sea=p.sea;c.lineWidth=4;c.strokeStyle=sea?'#1d3fa6':'#fff';c.fillStyle='#10162e';c.globalAlpha=al[p.t]*t[4];if(p.t==5){c.beginPath();c.moveTo(X,Y-5);c.lineTo(X+4.5,Y+3);c.lineTo(X-4.5,Y+3);c.fill()}else if(!isl){c.beginPath();c.arc(X,Y,p.t?2.2:3.2,0,7);c.fill()}
    c.globalAlpha=al[p.t];c.strokeText(p.n,x0,Y+1);if(sea)c.fillStyle='#fff';else c.globalAlpha=al[p.t]*t[4];c.fillText(p.n,x0,Y+1);if(++n>140)break}c.globalAlpha=1}
  o.view?.(this)}
}
