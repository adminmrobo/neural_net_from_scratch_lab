/* 신경망을 처음부터 — 2편부터 함께 쓰는 도우미 (빌드 때 각 페이지에 그대로 들어간다) */
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const REDUCE=matchMedia("(prefers-reduced-motion: reduce)").matches;
const COL={one:"#1f63c6",zero:"#c2610f",ink:"#16212b",mute:"#5b6874",rule:"#d5dbe2",panel:"#f6f8fa",grid:"rgba(22,33,43,.06)",g:"#13733a",r:"#c9302c",a:"#a35c00",m:"#9b3fb5",info:"#1e55c8",doc:"#7a3fd6",asst:"#c42a6e",fly:"#c93030",robo:"#0b7a86"};
const X=[[0,0],[0,1],[1,0],[1,1]],Y=[0,1,1,0];
const f2=v=>v.toFixed(2),f3=v=>v.toFixed(3),f4=v=>v.toFixed(4);
const sg=(v,d=2)=>(v<0?"−":"")+Math.abs(v).toFixed(d);
const ease=t=>t<0?0:t>1?1:t*t*(3-2*t);
const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");

/* ---------- 캐릭터 그림 ---------- */
const MOOD={asst:{neutral:"neutral",happy:"happy",point:"point",surprise:"surprise",think:"think",cheer:"cheer",wink:"wink",sparkle:"sparkle"},
  fly:{neutral:"fly_neutral",think:"fly_think",surprise:"fly_surprise",point:"fly_point",proud:"fly_proud",happy:"fly_happy"},
  robo:{neutral:"jup_neutral",point:"jup_point",proud:"jup_proud",sparkle:"jup_sparkle",sweat:"jup_sweat",happy:"jup_happy",think:"jup_think"},
  doc:{neutral:"doc_neutral",point:"doc_point",proud:"doc_proud",happy:"doc_proud",think:"doc_neutral"}};
function spriteKey(who,mood){const m=MOOD[who]||MOOD.asst;return m[mood]||m.neutral}
function fillCast(){$$("img[data-who]").forEach(im=>{const k=spriteKey(im.dataset.who,im.dataset.mood);if(SP[k])im.src=SP[k]})}

/* ---------- 1·2편 신경망: 입력 2 → 숨은 H (tanh) → 출력 1 (시그모이드), NumPy 코드와 같은 식 ---------- */
const sig=z=>1/(1+Math.exp(-z));
function mk(init){const H=init.W2.length;return{H,W1:[init.W1[0].slice(),init.W1[1].slice()],b1:new Array(H).fill(0),W2:init.W2.slice(),b2:0}}
function cp(n){return{H:n.H,W1:[n.W1[0].slice(),n.W1[1].slice()],b1:n.b1.slice(),W2:n.W2.slice(),b2:n.b2}}
function hid(n,x1,x2){const h=new Array(n.H);for(let j=0;j<n.H;j++)h[j]=Math.tanh(x1*n.W1[0][j]+x2*n.W1[1][j]+n.b1[j]);return h}
function fwd(n,x1,x2){const h=hid(n,x1,x2);let z=n.b2;for(let j=0;j<n.H;j++)z+=h[j]*n.W2[j];return sig(z)}
function step(n,lr){const H=n.H,hs=[],ps=[];for(let i=0;i<4;i++){const h=hid(n,X[i][0],X[i][1]);let z=n.b2;for(let j=0;j<H;j++)z+=h[j]*n.W2[j];hs.push(h);ps.push(sig(z))}
  const d2=ps.map((p,i)=>(p-Y[i])/4);const d1=hs.map((h,i)=>h.map((hv,j)=>d2[i]*n.W2[j]*(1-hv*hv)));
  for(let j=0;j<H;j++){let g=0;for(let i=0;i<4;i++)g+=hs[i][j]*d2[i];n.W2[j]-=lr*g}n.b2-=lr*(d2[0]+d2[1]+d2[2]+d2[3]);
  for(let k=0;k<2;k++)for(let j=0;j<H;j++){let g=0;for(let i=0;i<4;i++)g+=X[i][k]*d1[i][j];n.W1[k][j]-=lr*g}
  for(let j=0;j<H;j++){let g=0;for(let i=0;i<4;i++)g+=d1[i][j];n.b1[j]-=lr*g}}
const net2fn=n=>(u,v)=>fwd(n,u,v);
const net2W=n=>[[n.W1[0],n.W1[1]],n.W2.map(v=>[v])];   /* 그림용: 층별 연결 표 */
function predsF(fn){return X.map(x=>fn(x[0],x[1]))}
function errOf(ps){return ps.reduce((a,p,i)=>a+Math.abs(p-Y[i]),0)/4}
function okOf(ps){return ps.reduce((a,p,i)=>a+((p>.5?1:0)===Y[i]?1:0),0)}

/* ---------- 캔버스 도우미 ---------- */
function fit(cv,h){const dpr=devicePixelRatio||1,w=cv.parentElement.clientWidth-(cv.parentElement.classList.contains("box")?24:0);const W=Math.max(260,w);cv.width=W*dpr;cv.height=h*dpr;cv.style.height=h+"px";const c=cv.getContext("2d");c.setTransform(dpr,0,0,dpr,0,0);return{c,W,H:h}}
function txt(c,s,x,y,o={}){c.font=`${o.w||500} ${o.s||13}px ${o.mono?"ui-monospace,Menlo,monospace":"'IBM Plex Sans KR','Noto Sans KR',system-ui,sans-serif"}`;c.fillStyle=o.col||COL.ink;c.textAlign=o.a||"left";c.globalAlpha=o.al??1;c.fillText(s,x,y);c.globalAlpha=1;c.textAlign="left"}
function rr(c,x,y,w,h,r){c.beginPath();c.moveTo(x+r,y);c.arcTo(x+w,y,x+w,y+h,r);c.arcTo(x+w,y+h,x,y+h,r);c.arcTo(x,y+h,x,y,r);c.arcTo(x,y,x+w,y,r);c.closePath()}
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
function mix(a,b,t){const A=hx(a),B=hx(b);t=Math.max(0,Math.min(1,t));return`rgb(${A.map((v,i)=>Math.round(v+(B[i]-v)*t)).join(",")})`}
function pcol(p){p=Math.max(0,Math.min(1,p));return p<.5?mix("#c2610f","#ffffff",p*2*.85):mix("#ffffff","#1f63c6",(p-.5)*2*.95+.05)}
function grid(c,W,H){c.strokeStyle=COL.grid;c.lineWidth=1;for(let x=0;x<W;x+=24){c.beginPath();c.moveTo(x,0);c.lineTo(x,H);c.stroke()}for(let y=0;y<H;y+=24){c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke()}}
function stamp(c,W,s){txt(c,s||"설명용 모형 · 실제 데이터 아님",W-8,14,{a:"right",s:10.5,w:700,col:COL.a})}
function dot(c,x,y,r,fill,ring){if(ring&&ring!=="#fff"){c.beginPath();c.arc(x,y,r+2.5,0,7);c.lineWidth=3;c.strokeStyle=ring;c.stroke()}c.beginPath();c.arc(x,y,r,0,7);c.fillStyle=fill;c.fill();c.lineWidth=2;c.strokeStyle="#fff";c.stroke()}
/* 결정 지도 (평면): fn(u,v) = 예측 */
function mapFlat(c,x0,y0,S,fn,o={}){const lo=o.lo??-.25,hi=o.hi??1.25,N=o.N||40,cs=S/N;
  for(let a=0;a<N;a++)for(let b=0;b<N;b++){const u=lo+(a+.5)/N*(hi-lo),v=lo+(b+.5)/N*(hi-lo);c.fillStyle=fn?pcol(fn(u,v)):"#fff";c.fillRect(x0+a*cs,y0+S-(b+1)*cs,cs+.6,cs+.6)}
  c.strokeStyle=COL.rule;c.lineWidth=1;c.strokeRect(x0,y0,S,S);
  const P=(u,v)=>[x0+(u-lo)/(hi-lo)*S,y0+S-(v-lo)/(hi-lo)*S];
  if(o.axes!==false){txt(c,"입력 1 →",x0+S,y0+S+14,{a:"right",s:10.5,col:COL.mute});txt(c,"↑ 입력 2",x0,y0-5,{s:10.5,col:COL.mute})}
  X.forEach((x,i)=>{const [px,py]=P(x[0],x[1]);const p=fn?fn(x[0],x[1]):null;dot(c,px,py,o.r||8,Y[i]?COL.one:COL.zero,fn?(((p>.5?1:0)===Y[i])?COL.g:COL.r):"#fff");
    if(o.labels!==false)txt(c,`(${x[0]},${x[1]})`,px+(x[0]?-13:13),py+(x[1]?-13:21),{a:x[0]?"right":"left",s:11,mono:1,w:700})});
  return P}
/* 결정 지도 (입체): 높이 = 예측 */
function map3(c,cx,cy,S,fn,yaw,o={}){const N=o.N||20,lo=-.2,hi=1.2,cyw=Math.cos(yaw),syw=Math.sin(yaw),pit=.62,cp_=Math.cos(pit),sp_=Math.sin(pit);
  const pr=(u,v,z)=>{const x=u-.5,y=v-.5;const X1=x*cyw-y*syw,Y1=x*syw+y*cyw;return[cx+X1*S,cy+Y1*S*sp_-(Math.max(-.2,Math.min(1.2,z))-.5)*S*.42*cp_,Y1]};
  const q=[];for(let a=0;a<N;a++)for(let b=0;b<N;b++){const u0=lo+a/N*(hi-lo),u1=lo+(a+1)/N*(hi-lo),v0=lo+b/N*(hi-lo),v1=lo+(b+1)/N*(hi-lo);
    q.push([[u0,v0],[u1,v0],[u1,v1],[u0,v1]].map(([u,v])=>{const p=fn?fn(u,v):.5;return[pr(u,v,p),p]}))}
  q.sort((A,B)=>A.reduce((s,t)=>s+t[0][2],0)-B.reduce((s,t)=>s+t[0][2],0));
  q.forEach(pp=>{c.beginPath();pp.forEach((t,i)=>i?c.lineTo(t[0][0],t[0][1]):c.moveTo(t[0][0],t[0][1]));c.closePath();c.fillStyle=pcol(pp.reduce((s,t)=>s+t[1],0)/4);c.fill();c.strokeStyle="rgba(22,33,43,.10)";c.lineWidth=.6;c.stroke()});
  X.forEach((x,i)=>{const p=fn?fn(x[0],x[1]):.5;const [px,py]=pr(x[0],x[1],p);dot(c,px,py,o.r||6,Y[i]?COL.one:COL.zero,"#fff");if(o.labels!==false)txt(c,`(${x[0]},${x[1]})`,px,py-11,{a:"center",s:10.5,mono:1,w:700})})}
/* 신경망 그림 (층 여러 개): Ws[k] = 층 k의 연결 표 [입력 i][출력 j] */
function drawNetL(c,x,y,w,h,Ws,o={}){const sizes=[Ws[0].length].concat(Ws.map(M=>M[0].length)),L=sizes.length;
  const lx=k=>x+24+(w-48)*(L===1?.5:k/(L-1)),ly=(k,j)=>{const n=sizes[k];return n===1?y+h/2:y+h*(.08+.84*j/(n-1))};
  let mx=1e-6;Ws.forEach(M=>M.forEach(r=>r.forEach(v=>{mx=Math.max(mx,Math.abs(v))})));
  Ws.forEach((M,k)=>M.forEach((r,i)=>r.forEach((v,j)=>{c.strokeStyle=v>=0?COL.one:COL.zero;const t=Math.min(1,Math.abs(v)/mx);c.globalAlpha=(o.dim&&o.dim[k]!=null?o.dim[k]:1)*(.25+.75*t);c.lineWidth=.5+3*t;c.beginPath();c.moveTo(lx(k),ly(k,i));c.lineTo(lx(k+1),ly(k+1,j));c.stroke();c.globalAlpha=1})));
  sizes.forEach((n,k)=>{const nr=Math.max(4.5,Math.min(11,h/(n*2.8)));for(let j=0;j<n;j++){const v=o.acts&&o.acts[k]?o.acts[k][j]:null;
    const fill=v==null?"#fff":(k===L-1&&o.outP)?pcol(v):(v>=0?mix("#ffffff",COL.one,Math.min(1,Math.abs(v))):mix("#ffffff",COL.zero,Math.min(1,Math.abs(v))));
    dot(c,lx(k),ly(k,j),k===0?10:k===L-1?12:nr,fill,k===0?COL.r:k===L-1?COL.g:(o.hl===k?COL.a:COL.m))}
    if(o.label!==false)txt(c,k===0?"입력":k===L-1?"출력":`숨은 ${n}`,lx(k),y+h+14,{a:"center",s:10.5,col:o.hl===k?COL.a:COL.mute,w:o.hl===k?700:500})});
  return{lx,ly,sizes}}

/* ---------- 코드 색칠 ---------- */
function hlCode(s){return esc(s).replace(/\b(import|as|for|in|lambda|class|def|return|if|not|self)\b/g,'<span class="k">$1</span>').replace(/\b(\d+(?:\.\d+)?)\b/g,'<span class="num">$1</span>')}

/* ---------- 애니메이션 플레이어 (1편과 같은 동작) ---------- */
function makePlayer(P,S,ALT,CODE){
  $("#code").innerHTML=CODE.map((l,i)=>`<span class="ln" id="L${i+1}"><span class="n">${String(i+1).padStart(2," ")}</span>${hlCode(l[0])}${l[1]?"  <span class='c'>"+esc(l[1])+"</span>":""}</span>`).join("");
  const WHO={haru:["조수 하루",COL.asst],fly:["초파리 연구원",COL.fly],jup:["주판봇",COL.robo],doc:["박사",COL.doc]};
  const cv=$("#cv"),st={c:null,W:0,H:0};
  let started=false,part=0,si=0,f=0,playing=false,t0=performance.now(),lineStart=performance.now(),speed=1,ended=false,vis=true,lastTxt="",curEx="";
  const durOf=(p,i)=>(1.8+P[p].L[i][0].length*.1)/speed;
  const partDur=p=>P[p].L.reduce((a,_,i)=>a+durOf(p,i)+.6/speed,0);
  const navp=$("#parts");P.forEach((p,i)=>{const b=document.createElement("button");b.innerHTML=`${i}. ${esc(p.t)}<small>${p.L.length}마디</small><div class="bar"><i id="pb${i}"></i></div>`;b.onclick=()=>{ended=false;go(i);playOn()};navp.appendChild(b)});
  function renderSide(){$("#lines").innerHTML=P[part].L.map((l,i)=>`<li data-i="${i}" class="${i===si?"on":""}">${esc(l[0])}</li>`).join("");$("#ltitle").textContent=`장면 ${part} 대사 — ${P[part].t}`;$("#stitle").textContent=`${part}. ${P[part].t}`;
    $("#dots").innerHTML=P[part].L.map((_,i)=>`<button data-i="${i}" class="${i===si?"on":""}" aria-label="대사 ${i+1}">${i+1}</button>`).join("");
    for(let i=1;i<=CODE.length;i++)$("#L"+i).classList.toggle("hl",P[part].code.includes(i));[...navp.children].forEach((b,j)=>b.classList.toggle("on",j===part));
    const hl=$("#code .hl");if(hl&&started){const pre=$("#code");pre.scrollTop=Math.max(0,hl.offsetTop-pre.clientHeight/3)}}
  function setLine(i){si=i;f=0;lineStart=performance.now();renderSide();$("#alt").textContent=ALT[part]}
  function go(i,s=0){part=i;t0=performance.now();setLine(s)}
  function togglePlay(){if(ended){ended=false;go(0)}playing=!playing;started=true;$("#play").textContent=playing?"❚❚ 일시정지":"▶ 재생";if(playing)lineStart=performance.now()-f*durOf(part,si)*1000}
  const playOn=()=>{if(!playing)togglePlay()};
  function advance(){if(si+1<P[part].L.length)setLine(si+1);else if($("#auto").checked&&part<P.length-1)go(part+1);else{f=1;if(playing)togglePlay();if(part===P.length-1){ended=true;$("#play").textContent="↺ 처음부터"}}}
  $("#play").onclick=togglePlay;$("#prevp").onclick=()=>{ended=false;go(Math.max(0,part-1));playOn()};$("#nextp").onclick=()=>{ended=false;go(Math.min(P.length-1,part+1));playOn()};
  $("#dots").onclick=e=>{const b=e.target.closest("button");if(b){ended=false;setLine(+b.dataset.i);playOn()}};$("#lines").onclick=e=>{const l=e.target.closest("li");if(l){ended=false;setLine(+l.dataset.i);playOn()}};
  $("#spd").onchange=e=>{const k=f;speed=+e.target.value;lineStart=performance.now()-k*durOf(part,si)*1000};
  $("#stage").addEventListener("click",e=>{if(e.target.closest("button,a"))return;if(!playing)togglePlay();else advance()});
  document.addEventListener("keydown",e=>{const r=$("#anim").getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;if(["INPUT","SELECT","TEXTAREA","BUTTON"].includes(e.target.tagName)&&e.key===" ")return;if(e.key===" "){e.preventDefault();togglePlay()}if(e.key==="ArrowRight")advance();if(e.key==="ArrowLeft")si>0?setLine(si-1):go(Math.max(0,part-1))});
  const himg=$("#haru");
  function face(ex,bob){if(ex!==curEx){himg.src=SP[ex]||SP.neutral;curEx=ex;const k=ex.startsWith("fly_")?"fly":ex.startsWith("jup_")?"jup":ex.startsWith("doc_")?"doc":"haru",[n,col]=WHO[k];
    $("#whoname").textContent=n;$("#whoname").style.color=col;$("#caret").style.background=col;$("#bubble").style.borderColor=col;$("#bubble").style.boxShadow=`3px 3px 0 ${col}`;himg.style.borderColor=col;himg.alt=n}
    himg.style.transform=bob&&!REDUCE?"translateY(-3px)":"none"}
  new IntersectionObserver(es=>{vis=es[0].isIntersecting},{rootMargin:"100px"}).observe($("#stage"));
  function size(){const dpr=devicePixelRatio||1;st.W=cv.parentElement.clientWidth;st.H=Math.max(280,Math.min(Math.round(st.W*.6),460));cv.width=st.W*dpr;cv.height=st.H*dpr;cv.style.height=st.H+"px"}
  function draw(now){if(!vis)return;const T=(now-t0)/1000,el=(now-lineStart)/1000,d=durOf(part,si);
    if(playing){f=Math.min(1,el/d);if(el>d+.6/speed)advance()}else if(!started||el<d){f=Math.max(f,Math.min(1,el/d))}
    const line=P[part].L[si][0],nch=REDUCE?line.length:Math.min(line.length,Math.floor(el*24*speed)+1),typing=nch<line.length;
    const shown=line.slice(0,nch);if(shown!==lastTxt){$("#cur").textContent=shown;lastTxt=shown}$("#caret").style.visibility=typing?"visible":"hidden";
    face(P[part].L[si][1],typing&&Math.floor(now/160)%2===0);
    const dpr=devicePixelRatio||1,c=cv.getContext("2d");c.setTransform(dpr,0,0,dpr,0,0);c.clearRect(0,0,st.W,st.H);c.fillStyle="#fff";c.fillRect(0,0,st.W,st.H);grid(c,st.W,st.H);
    try{S[part](c,st.W,st.H,si,f,T)}catch(e){console.error(e)}
    const pos=(P[part].L.slice(0,si).reduce((a,_,i)=>a+durOf(part,i),0)+f*d)/partDur(part);
    for(let i=0;i<P.length;i++)$("#pb"+i).style.width=(i<part?100:i===part?Math.min(100,pos*100):0)+"%"}
  size();go(0);
  return{draw,size}}

/* ---------- 버튼 묶음 ---------- */
function btns(gid,vals,cur,fmt,on){const g=$(gid);vals.forEach(v=>{const b=document.createElement("button");b.className="bt";b.textContent=fmt(v);b.setAttribute("aria-pressed",String(v===cur));b.onclick=()=>{[...g.querySelectorAll("button")].forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");on(v)};g.appendChild(b)})}

/* ---------- 퀴즈 · 용어 · 진행 막대 ---------- */
const HINT_W="힌트: ";
function initQuiz(QZ){$$(".quiz").forEach(box=>{(QZ[box.dataset.quiz]||[]).forEach(q=>{const d=document.createElement("div");d.className="qz";d.innerHTML=`<div class="qq">${q.q}</div><div class="opts">${q.o.map((o,i)=>`<button data-i="${i}">${o}</button>`).join("")}</div>${q.hint?'<div class="hint">'+HINT_W+q.hint+"</div>":""}<div class="why"></div>`;
  d.querySelector(".opts").onclick=e=>{const b=e.target.closest("button");if(!b)return;const i=+b.dataset.i;b.classList.add(i===q.a?"right":"wrong");d.classList.add("done");
    d.querySelector(".why").innerHTML=i===q.a?`<b class="okc">맞아요.</b> ${q.why}`:`<b class="ngc">다시 생각해 볼까요?</b> 여기서 한 번 멈춰도 괜찮아요. 다른 답도 눌러 보세요.`};box.appendChild(d)})})}
function initGloss(GL){const tip=$("#tip");
  $$(".jt").forEach(el=>{el.tabIndex=0;el.setAttribute("role","button");const show=()=>{const g=GL[el.dataset.g];if(!g)return;tip.innerHTML=`<b>${g[0]}</b><br>${g[1]}`;tip.style.display="block";const r=el.getBoundingClientRect();tip.style.left=Math.max(8,Math.min(innerWidth-310,r.left))+"px";tip.style.top=(r.bottom+8+tip.offsetHeight>innerHeight?r.top-tip.offsetHeight-8:r.bottom+8)+"px"};
    el.addEventListener("click",e=>{e.stopPropagation();show()});el.addEventListener("mouseenter",show);el.addEventListener("mouseleave",()=>tip.style.display="none");el.addEventListener("keydown",e=>{if(e.key==="Enter")show()})});
  document.addEventListener("click",()=>tip.style.display="none");document.addEventListener("keydown",e=>{if(e.key==="Escape")tip.style.display="none"});
  addEventListener("scroll",()=>{const h=document.documentElement;$("#prog").style.width=(h.scrollTop/(h.scrollHeight-h.clientHeight)*100)+"%"},{passive:true})}
/* 대체 표지: 접힌 판 + 캐릭터 얼굴 */
function drawCover(fn,tag){const cv=$("#coverCv");const r=cv.getBoundingClientRect();const dpr=devicePixelRatio||1;const W=Math.max(300,r.width),H=W*9/16;cv.width=W*dpr;cv.height=H*dpr;const c=cv.getContext("2d");c.setTransform(dpr,0,0,dpr,0,0);
  c.fillStyle="#fff";c.fillRect(0,0,W,H);grid(c,W,H);map3(c,W*.62,H*.44,W*.3,fn,.72,{N:24,r:Math.max(5,W/90),labels:false});
  const faces=["f_haru","f_fly","f_jup","f_doc"],cols=[COL.asst,COL.fly,COL.robo,COL.doc],s=Math.min(W*.13,H*.24);
  faces.forEach((k,i)=>{const im=new Image();im.onload=()=>{const x=W*.04+i*(s+W*.012),y=H-s-H*.05;c.save();rr(c,x,y,s,s,10);c.clip();c.drawImage(im,x,y,s,s);c.restore();rr(c,x,y,s,s,10);c.lineWidth=2.5;c.strokeStyle=cols[i];c.stroke()};im.src=SP[k]||SP.neutral});
  txt(c,tag,W-14,H-14,{a:"right",s:Math.max(11,W/40),w:700,mono:1,col:COL.mute})}
/* 오차 곡선 (여러 줄): series=[{curve,col,name,k}], 걸음 축은 앞쪽을 늘린 눈금 */
function lossChart(cv,series,maxStep,o={}){const tmp=cv.getContext("2d");tmp.font="700 11px system-ui,sans-serif";const pw=Math.max(260,cv.parentElement.clientWidth-24)-48;let rows=series.length>1?1:0,lx=0;if(series.length>1)series.forEach(sr=>{const ww=tmp.measureText("● "+sr.name).width+16;if(lx+ww>pw){rows++;lx=0}lx+=ww});
  const g=fit(cv,(o.h||200)+rows*18),c=g.c,x0=40,y0=12,w=g.W-54,h=g.H-50-rows*18,mxE=o.max||.55,LX=st=>x0+Math.log10(1+st)/Math.log10(1+maxStep)*w;grid(c,g.W,g.H);
  c.strokeStyle=COL.rule;c.strokeRect(x0,y0,w,h);[0,.25,.5].forEach(v=>{const y=y0+h-v/mxE*h;c.strokeStyle=COL.grid;c.beginPath();c.moveTo(x0,y);c.lineTo(x0+w,y);c.stroke();txt(c,String(v),x0-4,y+4,{a:"right",s:10,mono:1,col:COL.mute})});
  [0,10,100,1000,maxStep].forEach(v=>txt(c,String(v),LX(v),y0+h+14,{a:"center",s:10,mono:1,col:COL.mute}));txt(c,"걸음 (앞쪽을 넓게 늘린 눈금)",x0+w,y0+h+30,{a:"right",s:10,col:COL.mute});
  series.forEach(sr=>{const every=sr.every||10;c.strokeStyle=sr.col;c.globalAlpha=.25;c.lineWidth=1.5;c.beginPath();sr.curve.forEach((e,i)=>{const x=LX(i*every),y=y0+h-Math.min(e,mxE)/mxE*h;i?c.lineTo(x,y):c.moveTo(x,y)});c.stroke();c.globalAlpha=1;
    const k=sr.k??sr.curve.length-1;c.lineWidth=2.5;c.beginPath();sr.curve.slice(0,k+1).forEach((e,i)=>{const x=LX(i*every),y=y0+h-Math.min(e,mxE)/mxE*h;i?c.lineTo(x,y):c.moveTo(x,y)});c.stroke();dot(c,LX(k*every),y0+h-Math.min(sr.curve[k],mxE)/mxE*h,4,sr.col,"#fff")});
  if(series.length>1){let x=x0,y=y0+h+48;c.font="700 11px system-ui,sans-serif";series.forEach(sr=>{const ww=c.measureText("● "+sr.name).width+16;if(x+ww>x0+w+8){x=x0;y+=18}txt(c,"● "+sr.name,x,y,{s:11,w:700,col:sr.col});x+=ww})}return g}
