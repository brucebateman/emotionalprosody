// Listening demo. Mean pitch (Hz), pitch SD (Hz), duration (s) and loudness (dB) are the speech means in
// Quinto, Thompson & Keating 2013, Table 1. The contour SHAPE is ours: a simulated phrase scaled to those
// numbers, with the falling trend for anger and rising, busier trend for happiness that the paper describes.
{
const E=[["Neutral",163.5,28.02,2.90,71.66,-.25,1],["Anger",213.5,41.35,2.42,73.76,-.9,1],["Fear",222.91,27.86,2.31,74.8,-.1,1],
["Happiness",233.7,58.89,2.85,73.99,.8,1.6],["Sadness",174.38,21.67,3.10,68.76,-.25,1],["Tenderness",169.33,33.12,3.24,68.76,-.25,1]]
.map(([name,f0,sd,dur,db,trend,busy])=>{
  const n=160,raw=[...Array(n)].map((_,i)=>{const t=i/(n-1);return trend*2*(t-.5)*1.1+Math.sin(t*busy*Math.PI*5+.6)*.9+Math.sin(t*busy*Math.PI*9.3)*.3});
  const m=raw.reduce((a,b)=>a+b)/n,s=Math.sqrt(raw.reduce((a,b)=>a+(b-m)**2,0)/n);
  return{name,f0,sd,dur,db,hz:raw.map(v=>f0+sd*(v-m)/s)}});
let ctx,playing;
function play(e,onEnd){
  const AC=window.AudioContext||window.webkitAudioContext;if(!AC)return false;
  ctx??=new AC();ctx.resume();playing?.stop();
  const t0=ctx.currentTime+.05,o=ctx.createOscillator(),f1=ctx.createBiquadFilter(),f2=ctx.createBiquadFilter(),g=ctx.createGain();
  o.type="sawtooth";o.frequency.setValueCurveAtTime(new Float32Array(e.hz),t0,e.dur);
  f1.type="lowpass";f1.frequency.value=650;f2.type="peaking";f2.frequency.value=320;f2.gain.value=8;
  const peak=.34*10**((e.db-74.8)/20),env=new Float32Array(200).map((_,i)=>peak*(.12+.88*Math.abs(Math.sin(i/199*Math.PI*6))**.6)*Math.min(1,i/8,(199-i)/12));
  g.gain.setValueAtTime(0,ctx.currentTime);g.gain.setValueCurveAtTime(env,t0,e.dur);
  o.connect(f1).connect(f2).connect(g).connect(ctx.destination);o.start(t0);o.stop(t0+e.dur+.05);
  o.onended=()=>{if(playing===o){playing=null;onEnd?.()}};playing=o;return t0}
const lab=document.getElementById("lab");
if(lab){
  const svg=lab.querySelector("svg"),keys=lab.querySelector(".keys"),read=document.getElementById("read");let cur=3,head=null;
  keys.innerHTML=E.map((e,i)=>`<button type="button" id="k${i}" aria-pressed="${i===cur}">${e.name}</button>`).join("");
  const draw=()=>{
    const W=svg.clientWidth,H=svg.clientHeight,L=52,R=14,T=12,B=34,x=s=>L+(W-L-R)*s/3.4,y=h=>H-B-(H-T-B)*(h-80)/290;
    svg.setAttribute("viewBox",`0 0 ${W} ${H}`);
    const line=e=>e.hz.map((h,i)=>(i?"L":"M")+x(e.dur*i/159).toFixed(1)+" "+y(h).toFixed(1)).join("");
    const e=E[cur],txt=(X,Y,t,a="start")=>`<text x="${X}" y="${Y}" fill="#e5bfd4" font-size="13" text-anchor="${a}">${t}</text>`;
    svg.innerHTML=[100,200,300].map(h=>`<path d="M${L} ${y(h)}H${W-R}" stroke="#fff" opacity=".16"/>`+txt(L-8,y(h)+4,h,"end")).join("")
      +[0,1,2,3].map(s=>txt(x(s),H-12,s+" s",s?"middle":"start")).join("")+txt(0,12,"Hz")
      +E.map((o,i)=>i===cur?"":`<path d="${line(o)}" fill="none" stroke="#fff" opacity=".2" stroke-width="2"/>`).join("")
      +`<path d="M${L} ${y(e.f0)}H${x(e.dur)}" stroke="#ff7a5c" stroke-dasharray="3 6" stroke-width="2"/>`
      +`<path d="${line(e)}" fill="none" stroke="#ff7a5c" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>`
      +`<circle id="dot" r="9" fill="#fff" cx="-20" cy="0"/>`;
    head=s=>{const i=Math.min(159,Math.max(0,Math.round(s/e.dur*159))),d=svg.querySelector("#dot");d.setAttribute("cx",x(s));d.setAttribute("cy",y(e.hz[i]))};
    read.textContent=`${e.name}: average pitch ${Math.round(e.f0)} Hz, spread ${Math.round(e.sd)} Hz, ${e.dur.toFixed(1)} seconds, ${e.db.toFixed(1)} dB`};
  const ro=new ResizeObserver(draw);ro.observe(svg);
  keys.onclick=ev=>{const b=ev.target.closest("button");if(!b)return;cur=+b.id.slice(1);
    for(const k of keys.children)k.setAttribute("aria-pressed",k===b);draw();
    const me=cur,t0=play(E[cur],draw);if(t0===false){read.textContent+=" (this browser cannot play the sound)";return}
    const tick=()=>{if(!playing||cur!==me)return;const s=ctx.currentTime-t0;if(s>=0&&s<=E[me].dur)head(s);requestAnimationFrame(tick)};tick()}}
const g=document.getElementById("guess");
if(g){
  const go=g.querySelector(".go"),keys=g.querySelector("[role=group]"),res=document.getElementById("res");let ans=null,right=0,n=0;
  keys.innerHTML=E.map((e,i)=>`<button type="button" id="g${i}" disabled>${e.name}</button>`).join("");
  go.onclick=()=>{if(ans===null){ans=Math.floor(Math.random()*6);res.textContent="Which feeling was that?";for(const b of keys.children)b.disabled=false}
    go.textContent="Play it again";play(E[ans])};
  keys.onclick=ev=>{const b=ev.target.closest("button");if(!b||ans===null)return;const i=+b.id.slice(1);n++;if(i===ans)right++;
    res.textContent=(i===ans?`Yes, ${E[ans].name.toLowerCase()}.`:`No, that was ${E[ans].name.toLowerCase()}.`)+` You have ${right} of ${n}. Blind guessing gets about 1 in 6.`;
    ans=null;go.textContent="Play a new one";for(const k of keys.children)k.disabled=true}}
for(const t of document.querySelectorAll("table.stack"))for(const r of t.tBodies[0].rows)[...r.cells].forEach((c,i)=>c.dataset.l=t.tHead.rows[0].cells[i].textContent);
}
