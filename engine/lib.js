const cl=x=>Math.max(0,Math.min(1,x));
const seg=(t,a,b)=>cl((t-a)/(b-a));
const E={
 oExpo:x=>{x=cl(x);return x>=1?1:1-Math.pow(2,-10*x)},
 oCub:x=>{x=cl(x);return 1-Math.pow(1-x,3)},
 iCub:x=>{x=cl(x);return x*x*x},
 ioCub:x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2},
 oBack:x=>{x=cl(x);const c=1.7,c3=c+1;return 1+c3*Math.pow(x-1,3)+c*Math.pow(x-1,2)},
};
const lerp=(a,b,u)=>a+(b-a)*u;
function set(el,p){
 const {x=0,y=0,s=1,o=1,b=0,r=0}=p;
 el.style.transform=`translate(-50%,-50%) translate(${x}px,${y}px) rotate(${r}deg) scale(${p.sx??s},${p.sy??s})`;
 el.style.opacity=o; el.style.filter=b>0.15?`blur(${b.toFixed(2)}px)`:'none';
 el.style.visibility=o<=0.001?'hidden':'visible';
}
// enter at ti (already moving), leave at to
function env(t,ti,to,c={}){
 const {dx=0,dy=90,s0=1.0,bl=16,d=0.6,od=0.32,ody=-90,odx=0,os=1,obl=18,r0=0}=c;
 if(t<ti) return {o:0};
 const u=E.oExpo((t-ti)/d);
 let p={x:dx*(1-u),y:dy*(1-u),s:lerp(s0,1,u),o:cl((t-ti)/(d*0.35)),b:bl*(1-E.oCub((t-ti)/(d*0.7))),r:r0*(1-u)};
 if(to!=null&&t>to){const v=E.iCub((t-to)/od); if(v>=1) return {o:0};
  p.x+=odx*v; p.y+=ody*v; p.s*=lerp(1,os,v); p.o*=1-v; p.b+=obl*v;}
 return p;
}
// seeded hash
function hash(n){n=Math.sin(n*127.1+311.7)*43758.5453;return n-Math.floor(n)}
// grain tile
function makeGrain(cv,alpha){const g=cv.getContext('2d');const w=cv.width,h=cv.height,id=g.createImageData(w,h);
 for(let i=0;i<w*h;i++){const v=Math.floor(hash(i*0.731)*255);id.data[i*4]=v;id.data[i*4+1]=v;id.data[i*4+2]=v;id.data[i*4+3]=alpha;}g.putImageData(id,0,0);}
function words(el){ // split text into word spans (keeps nested spans)
 const out=[]; const walk=n=>{ for(const c of [...n.childNodes]){ if(c.nodeType===3){ const parts=c.textContent.split(/(\s+)/); const frag=document.createDocumentFragment();
   for(const p of parts){ if(!p) continue; if(/^\s+$/.test(p)){frag.appendChild(document.createTextNode(p));continue;}
    const s=document.createElement('span'); s.className='w'; s.textContent=p; s.style.display='inline-block'; frag.appendChild(s); out.push(s);} c.replaceWith(frag);} else walk(c);} };
 walk(el); return out;}
function setW(w,p){const {y=0,o=1,b=0,s=1}=p; w.style.transform=`translateY(${y}px) scale(${s})`; w.style.opacity=o; w.style.filter=b>0.15?`blur(${b}px)`:'none';}
window.__ready=document.fonts.ready;
// ---- extras v2 ----
function stagger(ws,t,t0,to,gap=0.06,dy=60){ws.forEach((w,i)=>{const ti=t0+i*gap;const u=E.oExpo((t-ti)/0.55);
  let o=cl((t-ti)/0.18), y=dy*(1-u), b=12*(1-E.oCub((t-ti)/0.4));
  if(t<ti){o=0} if(to!=null&&t>to){const v=E.iCub((t-to)/0.3);o*=1-v;y-=80*v;b+=14*v}
  setW(w,{y,o,b});});}
// particle burst drawn on a canvas, deterministic
function burst(ctx,t,t0,x,y,n,cols,spread=520,seed=1){ if(t<t0||t>t0+1.2) return; const u=(t-t0)/1.2;
  for(let i=0;i<n;i++){const a=hash(seed*31+i)*Math.PI*2, sp=(0.35+hash(seed*17+i))*spread, g=900;
   const px=x+Math.cos(a)*sp*E.oCub(u), py=y+Math.sin(a)*sp*E.oCub(u)+g*u*u*0.6; const s=6+hash(i+seed)*10;
   ctx.globalAlpha=1-u; ctx.fillStyle=cols[i%cols.length]; ctx.save(); ctx.translate(px,py); ctx.rotate(u*8*hash(i)); ctx.fillRect(-s/2,-s/4,s,s/2); ctx.restore();}
  ctx.globalAlpha=1;}
function countUp(t,t0,t1,a,b){return Math.round(lerp(a,b,E.oCub(seg(t,t0,t1))))}
function whip(stage,mbg,t,cuts,amp=220){let smear=0,camY=0;for(const c of cuts){const d=t-c;if(d>-0.12&&d<0.14){const k=1-Math.abs(d)/0.14;smear=Math.max(smear,60*k);camY+=(d<0?1:-1)*amp*k*k;}}
  mbg.setAttribute('stdDeviation',`0 ${smear.toFixed(1)}`); stage.style.filter=smear>1?'url(#mb)':'none'; return camY;}
// ---- premium v3 ----
function set3d(el,p){const {x=0,y=0,z=0,s=1,o=1,b=0,rx=0,ry=0,rz=0}=p;
 el.style.transform=`translate(-50%,-50%) translate3d(${x}px,${y}px,${z}px) rotateX(${rx}deg) rotateY(${ry}deg) rotateZ(${rz}deg) scale(${s})`;
 el.style.opacity=o; el.style.filter=b>0.15?`blur(${b.toFixed(2)}px)`:'none'; el.style.visibility=o<=0.001?'hidden':'visible';}
// moves the .sh child of el across it between t0 and t0+dur
function shine(el,t,t0,dur=0.7){const s=el.querySelector(':scope > .sh'); if(!s) return; const u=seg(t,t0,t0+dur); s.style.left=(-60+180*E.ioCub(u))+'%'; s.style.opacity=(u>0&&u<1)?1:0;}
function chromeText(el,t,t0,dur=1.1){el.style.backgroundPosition=`${100-100*E.ioCub(seg(t,t0,t0+dur))}% 0`;}
