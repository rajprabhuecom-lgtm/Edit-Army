// R01 · "One sentence" · VimanaOS story reel (futuristic neon). Rahul is an example character.
const A=B.accent,G='#E9B949',C='#3fd2ff',P='#b07cff',RD='#ff4d5e',DK='#0b1114';
captions(['thousand','Sixteen','sentence-ல','இல்ல','Rahul','mix','Gold','buried','hire','opposite','யாரையுமே','Claude','Vimana','OS','Sort','AI','இடத்துல','magic','பாருங்க','fifteen','approved-ஆ','கேக்கணும்னு','VIMANA','PDF-ஆ'],17);
const sv=(p,x,y,w,h,inner,o='')=>el(`<svg class="abs" viewBox="0 0 ${w} ${h}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px;${o}">${inner}</svg>`,p);
const lab=(p,x,y,w,t,fs=38,o='')=>el(`<div class="card t" style="left:${x}px;top:${y}px;width:${w}px;height:${fs*2.1}px;border-radius:${fs}px;font-size:${fs}px;display:flex;align-items:center;justify-content:center;color:var(--text);white-space:nowrap;${o}">${t}</div>`,p);
const glow=(c,r=26)=>`box-shadow:0 0 ${r}px ${c}88,inset 0 0 ${r/2}px ${c}44;border-color:${c}`;

// ---------- global futuristic world: moving neon grid, particles, HUD, scanlines, flash
{const W=document.createElement('div');W.style.cssText='position:absolute;inset:0;overflow:hidden';document.body.insertBefore(W,$('#cap'));
 let g='';for(let i=-12;i<=12;i++)g+=`<line x1="${540+i*60}" y1="0" x2="${540+i*260}" y2="560" stroke="${A}" stroke-opacity=".22" stroke-width="2"/>`;
 const grid=sv(W,0,1380,1080,560,`<defs><linearGradient id="fg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".9"/><stop offset=".5" stop-color="#000" stop-opacity="0"/></linearGradient></defs>${g}<g class="hz"></g><rect width="1080" height="560" fill="url(#fg)"/>`);
 const hz=$('.hz',grid);const HL=[...Array(9)].map(()=>{const l=document.createElementNS(NS,'line');l.setAttribute('x1',-200);l.setAttribute('x2',1280);l.setAttribute('stroke',A);l.setAttribute('stroke-width',2);hz.appendChild(l);return l});
 const ring=sv(W,140,560,800,800,`<circle cx="400" cy="400" r="380" fill="none" stroke="${C}" stroke-opacity=".10" stroke-width="2" stroke-dasharray="6 18"/><circle cx="400" cy="400" r="300" fill="none" stroke="${A}" stroke-opacity=".08" stroke-width="40" stroke-dasharray="60 120"/>`,'transform-origin:50% 50%');
 const ps=[...Array(46)].map((_,i)=>{const d=el(`<div class="abs" style="width:${2+i%4*2}px;height:${2+i%4*2}px;border-radius:50%;background:${[A,C,P,G][i%4]};opacity:${.25+(i%5)*.1};box-shadow:0 0 8px ${[A,C,P,G][i%4]}"></div>`,W);return [d,(i*137)%1080,(i*263)%1920,.3+(i%7)*.12]});
 const hud=el(`<div class="abs" style="inset:0;pointer-events:none">${[[60,520,'0 0'],[1020,520,'90'],[60,1400,'270'],[1020,1400,'180']].map(([x,y,r])=>`<svg class="abs" viewBox="0 0 60 60" style="left:${x-30}px;top:${y-30}px;width:60px;height:60px;transform:rotate(${r=='0 0'?0:r}deg)"><path d="M4 40V4h36" fill="none" stroke="${C}" stroke-opacity=".55" stroke-width="5"/></svg>`).join('')}<div class="t" style="position:absolute;left:96px;top:1418px;font-size:22px;letter-spacing:6px;color:${C};opacity:.55">VIMANA OS · LIVE</div><div class="hudt t" style="position:absolute;right:96px;top:1418px;font-size:22px;letter-spacing:4px;color:${C};opacity:.55">00:00</div></div>`,W);
 const ht=$('.hudt',hud);
 frameFns.push(t=>{HL.forEach((l,i)=>{const k=((i/9+t*.18)%1),y=Math.pow(k,2.2)*560;l.setAttribute('y1',y);l.setAttribute('y2',y);l.setAttribute('stroke-opacity',(.05+k*.35).toFixed(2))});
  ring.style.transform=`rotate(${t*9}deg)`;ps.forEach(([d,x,y,s])=>{d.style.left=(x+Math.sin(t*s+y)*40)+'px';d.style.top=((y-t*60*s)%1920+1920)%1920+'px'});ht.textContent='00:'+String(Math.floor(t)).padStart(2,'0')});
 el('<div class="abs" style="inset:0;pointer-events:none;background:repeating-linear-gradient(0deg,#ffffff06 0 2px,transparent 2px 5px)"></div>',W);
}
const FL=[];const flash=(t,c='#fff',o=.75)=>FL.push([t,c,o]);
const shake=(e,t,a=18,n=6)=>{for(let i=0;i<n;i++)tl.to(e,{x:(i%2?-1:1)*a*(1-i/n),y:(i%3-1)*a*.5*(1-i/n),duration:.04},t+i*.04);tl.to(e,{x:0,y:0,duration:.05},t+n*.04)};
const wave=(p,x,y,c,t,s=900)=>{const d=el(`<div class="abs" style="left:${x-50}px;top:${y-50}px;width:100px;height:100px;border-radius:50%;border:8px solid ${c};opacity:0;box-shadow:0 0 30px ${c}"></div>`,p);tl.fromTo(d,{scale:.2,opacity:1},{scale:s/100,opacity:0,duration:.7,ease:'power2.out',immediateRender:false},t)};
const burst=(p,x,y,t,n=14,cs=[A,C,G])=>{for(let i=0;i<n;i++){const a=i/n*6.283,d=el(`<div class="abs" style="left:${x-9}px;top:${y-9}px;width:18px;height:18px;border-radius:9px;background:${cs[i%cs.length]};box-shadow:0 0 12px ${cs[i%cs.length]};opacity:0"></div>`,p);tl.fromTo(d,{x:0,y:0,opacity:1},{x:Math.cos(a)*(180+i%3*80),y:Math.sin(a)*(180+i%3*80),opacity:0,duration:.6,ease:'power2.out',immediateRender:false},t)}};
const stamp=(p,x,y,t,txt='✕',c=RD,fs=150)=>{const d=el(`<div class="abs t" style="left:${x}px;top:${y}px;font-weight:800;font-size:${fs}px;line-height:1;color:${c};text-shadow:0 0 30px ${c};transform-origin:50% 50%">${txt}</div>`,p);tl.fromTo(d,{scale:3,opacity:0,rotation:-20},{scale:1,opacity:1,rotation:-8,duration:.16,ease:'power3.in'},t);sfx('snap',t+.14);return d};

// person: x,y = feet. o: skin, shirt, hair, mus (moustache), suit, tie, glasses
function person(p,x,y,h,o={}){const w=h*.56,e=el(`<svg class="abs" viewBox="0 0 200 360" style="left:${x-w/2}px;top:${y-h}px;width:${w}px;height:${h}px;transform-origin:50% 100%">
 <ellipse cx="100" cy="354" rx="70" ry="8" fill="#000" opacity=".45"/>
 <path d="M30 352V250q0-60 70-60t70 60v102z" fill="${o.shirt||'#2a7fd4'}"/>${o.suit?`<path d="M30 352V250q0-60 70-60l-30 162zM170 352V250q0-60-70-60l30 162z" fill="${o.suit}"/>`:''}
 ${o.tie?`<path d="M92 196h16l6 18-14 70-14-70z" fill="${o.tie}"/>`:'<path d="M80 194l20 26 20-26" fill="none" stroke="#ffffff55" stroke-width="6"/>'}
 <rect x="84" y="160" width="32" height="40" rx="12" fill="${o.skin||'#c98a5e'}"/>
 <g class="hd"><circle cx="100" cy="112" r="64" fill="${o.skin||'#c98a5e'}"/><path d="M36 106q-2-66 64-68q66 2 64 68q-10-34-36-40q-40 16-92 40z" fill="${o.hair||'#17110d'}"/>
 <g class="eyes"><ellipse cx="78" cy="114" rx="8" ry="10" fill="${DK}"/><ellipse cx="122" cy="114" rx="8" ry="10" fill="${DK}"/><circle cx="81" cy="110" r="3" fill="#fff"/><circle cx="125" cy="110" r="3" fill="#fff"/></g>
 ${o.glasses?`<g fill="none" stroke="${o.glasses}" stroke-width="5"><circle cx="78" cy="114" r="18"/><circle cx="122" cy="114" r="18"/><path d="M96 114h8"/></g>`:''}
 ${o.mus?`<path d="M76 142q24-12 48 0q-24 6-48 0z" fill="${o.hair||'#17110d'}"/>`:''}
 <path class="mo" d="M84 152q16 12 32 0" fill="none" stroke="#5a2a1f" stroke-width="6" stroke-linecap="round"/></g></svg>`,p);return {el:e,mo:$('.mo',e),eyes:$('.eyes',e),hd:$('.hd',e)}}
const happy=(q,t)=>tl.to(q.mo,{attr:{d:'M80 148q20 22 40 0'},duration:.18},t);
const sad=(q,t)=>tl.to(q.mo,{attr:{d:'M84 158q16-12 32 0'},duration:.18},t);
const nod=(q,t,n=3)=>tl.to(q.hd,{rotation:8,svgOrigin:'100 170',duration:.12,yoyo:true,repeat:n*2-1},t);
// a contact token: round face badge
const tok=(p,x,y,s,c)=>el(`<svg class="abs" viewBox="0 0 100 100" style="left:${x-s/2}px;top:${y-s/2}px;width:${s}px;height:${s}px"><circle cx="50" cy="50" r="46" fill="${c}" /><circle cx="50" cy="40" r="17" fill="#0b1114" opacity=".55"/><path d="M20 84q30-34 60 0" fill="#0b1114" opacity=".55"/></svg>`,p);
const TC=[A,C,P,G,'#ff8a5c','#ff6fb1'];
const core=(p,x,y,s)=>{const e=sv(p,x-s/2,y-s/2,s,s,`<g transform="scale(${s/400})"><circle cx="200" cy="200" r="190" fill="#06141a" stroke="${C}" stroke-width="6"/><g class="r1"><circle cx="200" cy="200" r="160" fill="none" stroke="${A}" stroke-width="14" stroke-dasharray="70 40"/></g><g class="r2"><circle cx="200" cy="200" r="120" fill="none" stroke="${C}" stroke-width="6" stroke-dasharray="14 14"/></g><path d="M200 110l78 45v90l-78 45-78-45v-90z" fill="${A}" opacity=".18" stroke="${A}" stroke-width="8"/><text x="200" y="222" text-anchor="middle" font-family="ID" font-weight="800" font-size="62" fill="#fff">V·OS</text></g>`,'transform-origin:50% 50%');const r1=$('.r1',e),r2=$('.r2',e);frameFns.push(t=>{r1.setAttribute('transform',`rotate(${t*40} 200 200)`);r2.setAttribute('transform',`rotate(${-t*70} 200 200)`)});return e};

// ================= HOOK
scene('hook',(r,s)=>{
 const S=el('<div class="abs" style="inset:0"></div>',r);
 const num=el(`<div class="abs t" style="left:0;right:0;top:-10px;text-align:center;font-weight:800;font-size:200px;letter-spacing:-6px;color:#fff;text-shadow:0 0 40px ${A}">5,425</div>`,S);
 const sub=el(`<div class="abs t" style="left:0;right:0;top:200px;text-align:center;font-size:40px;letter-spacing:10px;color:${C}">CONTACTS</div>`,S);
 const c1=at('hook','contacts'),sx=at('hook','Sixteen'),gr=at('hook','groups'),se=at('hook','sentence-ல');
 frameFns.push(t=>{const k=Math.min(1,Math.max(0,(t-.0)/(c1-.0)));num.textContent=Math.round(1200+4225*Math.pow(k,.6)).toLocaleString('en-IN').replace(/,(\d{3})$/,',$1')});
 tl.fromTo(num,{scale:1.25},{scale:1,duration:.25,ease:'back.out(3)'},c1);sfx('snap',c1);flash(c1,A,.35);
 // 16 folders 4x4
 const F=[];for(let i=0;i<16;i++){const x=150+(i%4)*200,y=330+Math.floor(i/4)*130;const f=el(`<div class="abs" style="left:${x-80}px;top:${y-50}px;width:160px;height:100px;border-radius:14px;border:3px solid ${TC[i%6]};background:${TC[i%6]}22;opacity:0;box-shadow:0 0 18px ${TC[i%6]}66"></div>`,S);F.push([f,x,y]);tl.fromTo(f,{opacity:0,scale:.3},{opacity:1,scale:1,duration:.25,ease:'back.out(2)',immediateRender:false},gr-.35+i*.025)}
 sfx('whoosh',sx-.1);
 // 64 contact dots: chaos, then sorted into folders
 for(let i=0;i<64;i++){const c=TC[(i>>2)%6],d=tok(S,0,0,46,c);const fx=F[i>>2][1]-42+(i%4)*28,fy=F[i>>2][2]+2;let ox=(i*373)%1000+40,oy=300+(i*211)%480;
  frameFns.push(t=>{const k=Math.min(1,Math.max(0,(t-sx+.2)/.55)),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;const jx=Math.sin(t*7+i)*24*(1-e),jy=Math.cos(t*6+i*2)*24*(1-e);d.style.left=(ox+(fx-ox)*e+jx-23)+'px';d.style.top=(oy+(fy-oy)*e+jy-23)+'px';d.style.width=d.style.height=(46-18*e)+'px'})}
 for(let i=0;i<5;i++)sfx('pop',sx+.25+i*.07);
 const bar=el(`<div class="abs" style="left:110px;top:760px;width:860px;height:96px;border-radius:48px;background:#0d1b20;border:3px solid ${C};${glow(C)}"><div class="tx t" style="position:absolute;left:44px;top:0;line-height:92px;font-size:40px;color:#fff;white-space:nowrap"></div></div>`,S);
 tl.fromTo(bar,{opacity:0,y:60},{opacity:1,y:0,duration:.25},se-.5);const tx=$('.tx',bar),L='› sort my contacts by business';
 frameFns.push(t=>{const n=Math.max(0,Math.min(L.length,Math.floor((t-se+.3)/.025)));tx.textContent=L.slice(0,n)+(t%0.5<.25?'▍':'')});
 for(let i=0;i<8;i++)sfx('key',se-.3+i*.06,.7);flash(se+.15,C,.3);wave(S,540,808,C,se+.15,1200);
});
// ================= NO
scene('no',(r,s)=>{
 const it=[['Excel',at('no','Excel'),150,`<rect x="10" y="10" width="200" height="220" rx="20" fill="#1d6b3f"/>${[0,1,2,3].map(i=>`<rect x="34" y="${50+i*42}" width="152" height="26" rx="6" fill="#ffffff40"/>`).join('')}<text x="110" y="135" text-anchor="middle" font-family="ID" font-weight="800" font-size="90" fill="#fff">X</text>`],
  ['Team',at('no','Team'),540,''],['Code',at('no','Coding-உம்'),930,`<rect x="10" y="10" width="200" height="220" rx="20" fill="#20263a"/><text x="110" y="150" text-anchor="middle" font-family="ID" font-weight="800" font-size="96" fill="${P}">&lt;/&gt;</text>`]];
 it.forEach(([n,t,x,svg],i)=>{const w=el('<div class="abs" style="inset:0"></div>',r);
  if(n=='Team'){[-90,0,90].forEach((dx,k)=>{const q=person(w,x+dx,560,300,{shirt:'#3a4a5c',suit:'#1b2430',tie:RD,hair:'#111',skin:['#c98a5e','#a8714c','#d9a074'][k]});pop(q.el,s+.1+k*.05)})}
  else{const g=sv(w,x-110,270,220,240,svg);pop(g,s+i*.08)}
  const l=lab(w,x-130,620,260,n,40);pop(l,s+.1+i*.08);stamp(w,x-55,300,t,'✕',RD,170);tl.to(w,{opacity:.35,duration:.2},t+.2)});
 shake(r,at('no','Coding-உம்')+.15,22);
});
// ================= RAHUL
scene('rahul',(r,s)=>{
 const ra=at('rahul','Rahul'),st=at('rahul','steel'),tr=at('rahul','trading');
 const shop=sv(r,330,40,720,620,`<rect x="0" y="80" width="720" height="540" rx="18" fill="#152229" stroke="${C}" stroke-width="4"/><rect x="40" y="0" width="640" height="110" rx="16" fill="#0e1a20" stroke="${A}" stroke-width="5"/><text x="360" y="74" text-anchor="middle" font-family="ID" font-weight="800" font-size="54" fill="${A}" letter-spacing="4">STEEL TRADERS</text><g class="rods">${[...Array(9)].map((_,i)=>`<rect x="${70+i*66}" y="${300}" width="44" height="300" rx="10" fill="url(#st)"/>`).join('')}</g><defs><linearGradient id="st" x1="0" x2="1"><stop offset="0" stop-color="#5d6b74"/><stop offset=".5" stop-color="#e5edf2"/><stop offset="1" stop-color="#5d6b74"/></linearGradient></defs><rect class="sh" x="30" y="120" width="660" height="490" fill="#28343b"/>${[...Array(12)].map((_,i)=>`<line class="sl" x1="30" x2="690" y1="${140+i*40}" y2="${140+i*40}" stroke="#3a4a52" stroke-width="6"/>`).join('')}`,'overflow:hidden');
 pop(shop,s,{duration:.35});tl.to($$('.sh,.sl',shop),{attr:{transform:'translate(0 -480)'},duration:.6,ease:'power2.inOut'},st-.3);sfx('whoosh',st-.3);
 tl.fromTo($$('.rods rect',shop),{attr:{y:640}},{attr:{y:300},duration:.35,stagger:.05,ease:'back.out(1.6)'},st+.1);
 const q=person(r,230,840,560,{shirt:'#e9e2c0',hair:'#140f0b',mus:1,skin:'#b9784e'});tl.fromTo(q.el,{x:-500},{x:0,duration:.45,ease:'back.out(1.3)'},s-.05);sfx('whoosh',s);happy(q,ra);nod(q,ra+.1,2);
 const nm=lab(r,40,150,380,'RAHUL',58,`background:${A};border:0;color:#06231b;${glow(A)}`);pop(nm,ra);
 const ex=el(`<div class="abs t" style="left:40px;top:270px;font-size:28px;letter-spacing:3px;color:${G};border:2px solid ${G};border-radius:20px;padding:6px 18px">EXAMPLE STORY</div>`,r);pop(ex,ra+.25);
 const tg=lab(r,560,700,420,'Trading · Small biz',34);pop(tg,tr);
});
// ================= MESS
scene('mess',(r,s)=>{
 const ph=el(`<div class="abs" style="left:300px;top:0;width:480px;height:840px;border-radius:60px;background:#05090b;border:10px solid #3b464d;overflow:hidden;${glow(C,30)}"><div class="t" style="text-align:center;margin-top:24px;font-size:38px;color:#fff">Contacts</div><div class="ls abs" style="left:20px;top:90px;width:420px"></div></div>`,r);
 tl.fromTo(ph,{y:700},{y:0,duration:.4,ease:'power3.out'},s-.05);const ls=$('.ls',ph);
 for(let i=0;i<40;i++){const row=el(`<div style="height:84px;margin-bottom:12px;border-radius:22px;background:#132027;display:flex;align-items:center;gap:18px;padding-left:18px"><div style="width:56px;height:56px;border-radius:28px;background:${TC[i%6]}"></div><div style="width:${120+(i*53)%160}px;height:18px;border-radius:9px;background:#3a474e"></div></div>`,ls)}
 const fu=at('mess','full-ஆ');frameFns.push(t=>{ls.style.transform=`translateY(${-Math.max(0,t-s)*260}px)`});
 const W=[['Customers',at('mess','Customers'),60,120,A],['Suppliers',at('mess','suppliers'),800,180,C],['Family',at('mess','family'),40,420,'#ff6fb1'],['Old leads',at('mess','old'),790,470,G]];
 const tags=W.map(([n,t,x,y,c])=>{const d=lab(r,x,y,250,n,36,`${glow(c)};color:#fff`);pop(d,t);return d});
 const mx=at('mess','mix');tags.forEach((d,i)=>{tl.to(d,{x:(i%2?-1:1)*180,y:(i<2?1:-1)*120,rotation:(i%2?-1:1)*25,duration:.35,ease:'power2.inOut'},mx).to(d,{x:0,y:0,rotation:0,duration:.35},mx+.4)});shake(ph,mx,16);sfx('whoosh',mx);
 const gd=at('mess','Gold'),bu=at('mess','buried');const coins=[];for(let i=0;i<14;i++){const c=sv(r,330+(i%7)*60,560+Math.floor(i/7)*50,90,56,`<ellipse cx="45" cy="34" rx="44" ry="20" fill="#a97a1c"/><ellipse cx="45" cy="26" rx="44" ry="20" fill="${G}"/><ellipse cx="45" cy="26" rx="26" ry="10" fill="#f6d47c"/>`,`filter:drop-shadow(0 0 14px ${G})`);coins.push(c);tl.fromTo(c,{y:-500,opacity:0},{y:0,opacity:1,duration:.3,ease:'power2.in',immediateRender:false},gd-.15+i*.03)}
 sfx('ding',gd);sfx('ding',gd+.15);flash(gd,G,.3);
 const pile=el(`<div class="abs" style="left:290px;top:860px;width:500px;height:360px;border-radius:30px;background:repeating-linear-gradient(170deg,#1b262d 0 40px,#24323a 40px 80px)"></div>`,ph.parentNode);tl.set(pile,{opacity:0},0).set(pile,{opacity:1},bu-.2);tl.to(pile,{y:-380,duration:.5,ease:'power2.in'},bu-.2);tl.to(coins,{opacity:.15,duration:.4},bu);sfx('snap',bu+.2);
 const q=person(r,140,840,300,{shirt:'#e9e2c0',mus:1,skin:'#b9784e'});pop(q.el,s+.3);sad(q,fu);tl.to(q.hd,{rotation:-10,svgOrigin:'100 170',duration:.3},bu);
});
// ================= TWIST
scene('twist',(r,s)=>{
 const sa=at('twist','sales'),hi=at('twist','hire'),op=at('twist','opposite'),no=at('twist','யாரையுமே');
 const po=el(`<div class="abs t" style="left:300px;top:20px;width:480px;height:250px;border-radius:24px;background:#f3efe2;color:${DK};text-align:center;font-weight:800;font-size:96px;line-height:170px;transform-origin:50% 0">HIRE!<div style="font-size:30px;line-height:20px;color:#55606a">SALES TEAM · NOW</div></div>`,r);pop(po,hi-.1);
 const team=[-300,-100,100,300].map((dx,k)=>{const q=person(r,540+dx,840,360,{shirt:'#dfe6ee',suit:['#1b2430','#2b1d3a','#1d3326','#3a2a1b'][k],tie:[RD,G,C,A][k],hair:'#111',skin:['#c98a5e','#a8714c','#d9a074','#8f5f3f'][k],glasses:k==1?'#222':0});tl.fromTo(q.el,{x:(dx<0?-1:1)*900},{x:0,duration:.45,ease:'power3.out'},sa-.2+k*.08);happy(q,hi);return q});sfx('whoosh',sa-.2);
 const ra=person(r,540,840,420,{shirt:'#e9e2c0',mus:1,skin:'#b9784e'});tl.set(ra.el,{opacity:0},0).fromTo(ra.el,{scale:0,opacity:1},{scale:1,opacity:1,duration:.4,ease:'back.out(2)',immediateRender:false},op-.25);
 tl.fromTo(r,{rotationY:0},{rotationY:360,duration:.5,ease:'power2.inOut'},op-.3);flash(op,P,.4);wave(r,540,500,P,op,1100);sfx('whoosh',op-.2);
 team.forEach((q,k)=>{tl.to(q.el,{x:(k<2?-1:1)*900,rotation:(k<2?-1:1)*40,opacity:0,duration:.45,ease:'power2.in'},no+k*.05)});
 const L=el(`<div class="abs" style="left:300px;top:20px;width:240px;height:250px;overflow:hidden;border-radius:24px 0 0 24px"></div>`,r),R2=el(`<div class="abs" style="left:540px;top:20px;width:240px;height:250px;overflow:hidden;border-radius:0 24px 24px 0"></div>`,r);
 tl.set([L,R2],{opacity:0},0);[L,R2].forEach((h,k)=>{const c=po.cloneNode(true);c.style.left=(k?-240:0)+'px';c.style.top='0';h.appendChild(c)});
 tl.set(po,{opacity:0},no).set([L,R2],{opacity:1},no).to(L,{x:-260,y:300,rotation:-30,opacity:0,duration:.6,ease:'power2.in'},no+.05).to(R2,{x:260,y:300,rotation:30,opacity:0,duration:.6,ease:'power2.in'},no+.05);sfx('snap',no);shake(r,no,20);
 happy(ra,no+.3);stamp(r,640,300,no+.35,'0 HIRED',G,70);
});
// ================= REVEAL
scene('reveal',(r,s)=>{
 const cl=at('reveal','Claude'),co=at('reveal','connect'),ty=at('reveal','type'),so=at('reveal','Sort');
 const lap=el(`<div class="abs" style="left:110px;top:40px;width:860px;height:520px;border-radius:30px;background:#0a1418;border:4px solid ${C};${glow(C,40)}"><div style="height:56px;border-bottom:2px solid #1e3238;display:flex;gap:12px;align-items:center;padding-left:22px">${[RD,G,A].map(c=>`<div style="width:18px;height:18px;border-radius:9px;background:${c}"></div>`).join('')}<div class="t" style="margin-left:20px;font-size:26px;color:${C};letter-spacing:3px">CLAUDE × VIMANA OS</div></div><div class="msg t abs" style="left:46px;top:330px;right:46px;height:110px;border-radius:24px;background:#13262c;font-size:44px;line-height:110px;padding-left:30px;color:#fff;white-space:nowrap"></div></div>`,r);
 tl.fromTo(lap,{scaleY:.02,opacity:0},{scaleY:1,opacity:1,duration:.35,ease:'power3.out',transformOrigin:'50% 50%'},s);sfx('whoosh',s);
 const b=bot(lap,60,80,200);pop(b,cl);sfx('ding',cl+.1);const nm=lab(lap,280,110,240,'Claude',40,`${glow(A)};color:#fff`);pop(nm,cl+.1);
 const k=core(lap,700,200,230);pop(k,co-.35);const cab=sv(lap,260,180,380,60,`<path class="cb" d="M0 30H380" stroke="${A}" stroke-width="10" stroke-dasharray="380" stroke-dashoffset="380" stroke-linecap="round" style="filter:drop-shadow(0 0 10px ${A})"/>`);tl.to($('.cb',cab),{attr:{'stroke-dashoffset':0},duration:.35},co);sfx('snap',co+.3);flash(co+.3,A,.3);
 const msg=$('.msg',lap),L='Sort my contacts by business.';frameFns.push(t=>{const n=Math.max(0,Math.min(L.length,Math.floor((t-ty)/.05)));msg.textContent=t<ty?'':L.slice(0,n)+(n<L.length&&t%0.4<.2?'▍':'')});for(let i=0;i<14;i++)sfx('key',ty+i*.09,.7);
 // the big moment: everything sorts
 tl.to(msg,{background:A,color:'#06231b',duration:.15},so+.4);flash(so+.4,'#fff',.85);wave(r,540,330,A,so+.4,1600);shake(r,so+.45,26);burst(r,540,330,so+.45,22,[A,C,G,P]);sfx('snap',so+.4);
 for(let i=0;i<16;i++){const f=el(`<div class="abs" style="left:${110+(i%8)*110}px;top:${620+Math.floor(i/8)*110}px;width:90px;height:80px;border-radius:12px;border:3px solid ${TC[i%6]};background:${TC[i%6]}33;box-shadow:0 0 14px ${TC[i%6]}"></div>`,r);tl.fromTo(f,{opacity:0,y:-300,scale:.3},{opacity:1,y:0,scale:1,duration:.3,ease:'back.out(2)',immediateRender:false},so+.5+i*.03)}
});
// ================= OS
scene('os',(r,s)=>{
 const k=core(r,540,430,420);pop(k,s,{duration:.5});wave(r,540,430,C,s+.1,1200);const b=bot(r,455,-20,170);pop(b,at('os','AI'));tl.to(b,{y:-24,duration:.15,yoyo:true,repeat:5},at('os','AI')+.1);flash(at('os','AI'),C,.25);
 const tg=lab(r,300,690,480,'ONE SYSTEM',46,`background:${A};border:0;color:#06231b;${glow(A)}`);pop(tg,at('os','system'));sfx('ding',at('os','system'));
 const ru=at('os','run');for(let i=0;i<6;i++){const a=i/6*6.283,d=el(`<div class="abs" style="left:530px;top:420px;width:20px;height:20px;border-radius:10px;background:${TC[i]};box-shadow:0 0 14px ${TC[i]}"></div>`,r);frameFns.push(t=>{const g=t-ru;d.style.opacity=g>0?1:0;d.style.transform=`translate(${Math.cos(a+t*3)*250}px,${Math.sin(a+t*3)*250}px)`})}
});
scene('mods',(r,s)=>{
 const k=core(r,540,400,330);tl.fromTo(k,{scale:1.25},{scale:1,duration:.3},s);
 const M=[['CRM','CRM',A,'👥'],['WhatsApp','WhatsApp',C,'💬'],['Website','website',P,'🌐'],['Instagram','Instagram','#ff6fb1','📸'],['Courses','courses',G,'🎓']];
 const pos=[[150,230],[930,230],[130,600],[950,600],[540,780]];
 const tiles=M.map(([n,w,c,ic],i)=>{const t=at('mods',w),[x,y]=pos[i];const d=el(`<div class="abs" style="left:${x-115}px;top:${y-85}px;width:230px;height:170px;border-radius:30px;background:#0d1a1f;border:3px solid ${c};${glow(c)};display:flex;flex-direction:column;align-items:center;justify-content:center"><div style="font-size:66px;line-height:1">${ic}</div><div class="t" style="font-size:34px;color:#fff;margin-top:6px">${n}</div></div>`,r);
  tl.fromTo(d,{x:540-x,y:400-y,scale:0,opacity:0},{x:0,y:0,scale:1,opacity:1,duration:.4,ease:'back.out(1.6)',immediateRender:false},t-.05);sfx('pop',t);
  const ln=sv(r,0,0,1080,860,`<line x1="540" y1="400" x2="${x}" y2="${y}" stroke="${c}" stroke-width="5" stroke-dasharray="12 10" opacity=".8"/>`);tl.fromTo(ln,{opacity:0},{opacity:1,duration:.2},t+.1);return d});
 const all=at('mods','இடத்துல');tl.fromTo(k,{scale:1},{scale:1.18,duration:.18,yoyo:true,repeat:3,immediateRender:false},all);tiles.forEach((d,i)=>tl.to(d,{y:-20,duration:.12,yoyo:true,repeat:1},all+i*.06));flash(all,A,.35);wave(r,540,400,A,all,1300);sfx('ding',all);
});
// ================= DOES
scene('does',(r,s)=>{
 const b=bot(r,40,330,260);pop(b,s);const N=[['Reads contacts','contacts-ஐ','📇'],['Builds groups','groups','🗂️'],['Writes WhatsApp templates','templates','💬'],['Posts your reels','post','🎬']];
 N.forEach(([n,w,ic],i)=>{const t=at('does',w);const c=el(`<div class="card" style="left:340px;top:${20+i*205}px;width:700px;height:180px;border-radius:40px"><div style="position:absolute;left:30px;top:44px;font-size:76px;line-height:1">${ic}</div><div class="t" style="position:absolute;left:140px;top:0;line-height:176px;font-size:40px;color:var(--text)">${n}</div><div class="sw" style="position:absolute;right:28px;top:56px;width:118px;height:64px;border-radius:32px;background:#39464c"><div class="kn" style="position:absolute;left:7px;top:7px;width:50px;height:50px;border-radius:25px;background:#fff"></div></div></div>`,r);
  tl.fromTo(c,{x:800},{x:0,duration:.35,ease:'back.out(1.4)'},t-.35);sfx('whoosh',t-.35);tl.to($('.kn',c),{x:54,duration:.14},t+.15).to($('.sw',c),{background:A,duration:.14},t+.15).to(c,{borderColor:A,background:B.tint,boxShadow:`0 0 26px ${A}88`,duration:.14},t+.15);sfx('ding',t+.18);
  tl.to(b,{y:i*205-330+40,duration:.3,ease:'power2.inOut'},t-.2)});
});
// ================= NEXT (second hook)
scene('next',(r,s)=>{
 const mg=at('next','magic'),lk=at('next','பாருங்க');
 const f=el(`<div class="abs" style="left:290px;top:200px;width:500px;height:340px;border-radius:30px;border:6px solid ${G};background:${G}22;${glow(G,40)};transform-origin:50% 50%"><div class="t" style="text-align:center;margin-top:120px;font-size:54px;color:#fff">STEEL BUYERS</div></div>`,r);pop(f,s);
 tl.to(f,{scale:1.7,duration:2.2,ease:'power1.in'},s+.2);burst(r,540,370,mg,18,[G,'#fff',P]);flash(mg,G,.4);sfx('ding',mg);sfx('ice',mg+.05);
 for(let i=0;i<10;i++){const st=el(`<div class="abs" style="left:${200+(i*83)%700}px;top:${120+(i*137)%560}px;font-size:${40+i%3*20}px;color:${[G,'#fff',P][i%3]}">✦</div>`,r);tl.fromTo(st,{scale:0,opacity:0},{scale:1,opacity:1,duration:.2,yoyo:true,repeat:3,immediateRender:false},mg+i*.06)}
 const eye=sv(r,390,560,300,180,`<path d="M10 90Q150-40 290 90Q150 220 10 90z" fill="#fff"/><circle class="ir" cx="150" cy="90" r="56" fill="${C}"/><circle cx="150" cy="90" r="26" fill="${DK}"/><circle cx="170" cy="72" r="10" fill="#fff"/>`,'transform-origin:50% 50%');tl.fromTo(eye,{scaleY:0},{scaleY:1,duration:.25,ease:'back.out(2)'},lk-.1);sfx('whoosh',lk-.1);wave(r,540,650,C,lk,1000);
});
// ================= RAMP
scene('ramp',(r,s)=>{
 const d1=at('ramp','Day'),te=at('ramp','ten'),d2=at('ramp','Day',2),fi=at('ramp','fifteen'),pe=at('ramp','Personal-ஆ'),ap=at('ramp','approved-ஆ'),wk=at('ramp','work');
 const cal=el(`<div class="abs" style="left:60px;top:20px;width:300px;height:300px;border-radius:30px;background:var(--sheet);overflow:hidden;${glow(C)}"><div style="height:80px;background:${C};color:#04212b;font-weight:800;font-size:40px;line-height:80px;text-align:center">DAY</div><div class="dn t" style="text-align:center;font-weight:800;font-size:170px;line-height:210px;color:${DK}">1</div></div>`,r);pop(cal,d1-.1);
 tl.call(()=>{},null,d2);frameFns.push(t=>{$('.dn',cal).textContent=t<d2?'1':'2'});tl.fromTo(cal,{rotationX:0},{rotationX:360,duration:.4},d2-.05);sfx('whoosh',d2);
 const cnt=el(`<div class="abs t" style="left:60px;top:340px;width:300px;text-align:center;font-weight:800;font-size:96px;color:${A};text-shadow:0 0 24px ${A}">0</div>`,r);frameFns.push(t=>{cnt.textContent=t<te?'0':t<fi?'10':'15'});tl.fromTo(cnt,{scale:1.5},{scale:1,duration:.2},te).fromTo(cnt,{scale:1.5},{scale:1,duration:.2,immediateRender:false},fi);
 const cu=[...Array(15)].map((_,i)=>{const q=tok(r,470+(i%5)*120,120+Math.floor(i/5)*150,96,'#4b5860');return q});
 cu.forEach((q,i)=>{const t=(i<10?te+.1+i*.07:fi+.1+(i-10)*.08),bb=el(`<div class="abs" style="left:420px;top:700px;width:70px;height:50px;border-radius:16px 16px 16px 4px;background:${A};opacity:0;box-shadow:0 0 14px ${A}"></div>`,r);
  const [x,y]=[470+(i%5)*120,120+Math.floor(i/5)*150];tl.fromTo(bb,{x:-300,y:0,opacity:1},{x:x-420-35,y:y-700-60,opacity:1,duration:.35,ease:'power2.out',immediateRender:false},t).to(bb,{opacity:0,duration:.1},t+.35);
  tl.to($('circle',q),{attr:{fill:TC[i%6]},duration:.12},t+.33);sfx('pop',t+.33,.6)});
 const ht=el(`<div class="abs" style="left:60px;top:500px;font-size:120px;filter:drop-shadow(0 0 20px #ff6fb1)">💗</div>`,r);pop(ht,pe);
 tick(r,240,520,130,ap);const ok=lab(r,60,700,330,'Approved',40,`${glow(A)};color:#fff`);pop(ok,ap+.05);
 const b=bot(r,860,560,170);pop(b,wk-.2);tl.to(b,{y:-26,duration:.12,yoyo:true,repeat:5},wk);
});
// ================= LESSON
scene('lesson',(r,s)=>{
 const co=at('lesson','Coding'),ke=at('lesson','கேக்கணும்னு');
 const cd=sv(r,170,120,320,320,`<rect x="10" y="10" width="300" height="300" rx="40" fill="#20263a" stroke="${P}" stroke-width="6"/><text x="160" y="200" text-anchor="middle" font-family="ID" font-weight="800" font-size="130" fill="${P}">&lt;/&gt;</text>`);pop(cd,s);stamp(r,250,150,co+.3,'✕',RD,240);tl.to(cd,{opacity:.25,duration:.2},co+.45);
 const q=el(`<div class="abs" style="left:560px;top:110px;width:400px;height:340px;border-radius:50px 50px 50px 10px;background:#0d1a1f;border:5px solid ${A};${glow(A,40)};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:200px;color:${A}">?</div>`,r);pop(q,ke-.1);flash(ke,A,.3);wave(r,760,280,A,ke,900);
 const ra=person(r,280,840,330,{shirt:'#e9e2c0',mus:1,skin:'#b9784e'});pop(ra.el,s+.2);happy(ra,ke);nod(ra,ke+.1,2);const b=bot(r,700,520,240);pop(b,ke+.15);
});
// ================= CTA
scene('cta',(r,s)=>{
 const cm=at('cta','Comment'),vm=at('cta','VIMANA'),pd=at('cta','PDF-ஆ');
 const bar=el(`<div class="abs" style="left:80px;top:20px;width:920px;height:150px;border-radius:75px;background:var(--sheet);${glow(A,30)}"></div>`,r);pop(bar,cm-.1);
 const tx=el(`<div class="abs" style="left:58px;top:0;line-height:150px;font-weight:800;font-size:76px;color:${DK};letter-spacing:4px"></div>`,bar),sb=sv(bar,788,18,114,114,`<circle cx="57" cy="57" r="57" fill="${A}"/><path d="M57 84V32M34 54l23-23 23 23" fill="none" stroke="#06231b" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>`);
 for(let i=0;i<6;i++)sfx('key',vm+i*.08);frameFns.push(t=>{const n=Math.max(0,Math.min(6,Math.floor((t-vm)/.08)+1));tx.innerHTML=t<vm?'<span style="color:#9aa4ad;font-weight:700;letter-spacing:0">Add a comment…</span>':'VIMANA'.slice(0,n)});tl.to(sb,{scale:.8,transformOrigin:'50% 50%',duration:.1,yoyo:true,repeat:1},vm+.6);flash(vm+.6,A,.3);burst(r,540,95,vm+.65,16);
 const pg=el(`<div class="abs" style="left:300px;top:230px;width:480px;height:590px;border-radius:26px;background:#fff;color:${DK};overflow:hidden;box-shadow:0 0 60px ${A}99"><div style="height:150px;background:linear-gradient(135deg,${A},${C});font-weight:800;font-size:40px;line-height:46px;padding:30px 28px;color:#04212b">VimanaOS + Claude<br>10 Prompts PDF</div>${[...Array(6)].map((_,i)=>`<div class="abs" style="left:34px;top:${180+i*64}px;width:46px;height:46px;border-radius:14px;background:${DK};color:#fff;font-weight:800;font-size:28px;line-height:46px;text-align:center">${i+1}</div><div class="abs" style="left:100px;top:${196+i*64}px;width:${[300,250,320,270,310,240][i]}px;height:16px;border-radius:8px;background:#c9d1d7"></div>`).join('')}</div>`,r);
 tl.fromTo(pg,{y:500,rotation:12,opacity:0},{y:0,rotation:-3,opacity:1,duration:.5,ease:'back.out(1.3)'},pd-.4);sfx('whoosh',pd-.4);sfx('ding',pd+.1);wave(r,540,520,A,pd+.1,1100);
 const ra=person(r,150,840,300,{shirt:'#e9e2c0',mus:1,skin:'#b9784e'});pop(ra.el,s+.2);happy(ra,s+.3);nod(ra,pd,3);const b=bot(r,840,560,200);pop(b,s+.3);tl.to(b,{y:-24,duration:.14,yoyo:true,repeat:7},pd);
});
// flashes on top of everything
{FL.forEach(([t,c,o])=>{const d=el(`<div class="abs" style="inset:0;background:${c};opacity:0;pointer-events:none;mix-blend-mode:screen"></div>`,document.body);tl.fromTo(d,{opacity:o},{opacity:0,duration:.35,ease:'power2.out',immediateRender:false},t)})}
