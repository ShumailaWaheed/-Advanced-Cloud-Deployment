const {chromium}=require('playwright');const fs=require('fs');
const U='http://localhost:8765/';
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1080,height:1080},deviceScaleFactor:2});
const p=await ctx.newPage();p.on('dialog',d=>d.accept());
await p.goto(U+'app.html');await p.waitForTimeout(1000);
if(await p.getByText('Load sample data to explore').count()){await p.getByText('Load sample data to explore').first().click();await p.waitForTimeout(800);
await p.getByRole('button',{name:'Load sample data'}).first().click();await p.waitForTimeout(1500);
for(const n of ['Load','Confirm','Yes','OK']){const x=p.getByRole('button',{name:n,exact:true});if(await x.count()){await x.first().click();break;}}}
await p.waitForTimeout(1000);await p.close();
const s=await ctx.newPage();s.on('dialog',d=>d.accept());await s.goto(U+'stage.html');
await s.evaluate(()=>document.getElementById('mob').src='app.html');await s.waitForTimeout(3500);
const f=s.frame({url:/app.html/,name:''})||s.frames()[1];const fr=s.frames().filter(x=>/app.html/.test(x.url()));const A=fr[0],M=fr[1];
for(const x of fr)await x.addStyleTag({content:'.toast,#toast{display:none!important}'});
const W=ms=>s.waitForTimeout(ms);
const box=async fn=>A.evaluate(fn);
const navR=t=>box(`(()=>{const e=[...document.querySelectorAll('#nav button')].find(b=>b.innerText.includes(${JSON.stringify(t)}));const r=e.getBoundingClientRect();return [r.x+r.width*.45,r.y+r.height/2]})()`);
const btnR=t=>box(`(()=>{const e=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==${JSON.stringify(t)}&&b.getBoundingClientRect().width>0);const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()`);
const cur=async([x,y])=>s.evaluate(([x,y])=>S.cur(x-6,y-3),[x,y]);
const clickNav=async t=>{await s.evaluate(()=>S.click());await A.evaluate(t=>[...document.querySelectorAll('#nav button')].find(b=>b.innerText.includes(t)).click(),t);};
const clickBtn=async t=>{await s.evaluate(()=>S.click());await A.evaluate(t=>[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==t&&b.getBoundingClientRect().width>0).click(),t);};
const cap=(h,u)=>s.evaluate(([h,u])=>S.cap(h,u),[h,u]);
const zoom=(z,x,y)=>s.evaluate(([z,x,y])=>S.zoom(z,x*.74667,y*.74667),[z,x,y]);
await s.evaluate(()=>{document.getElementById('cap').innerHTML='Your whole clinic in <em>one app</em>';document.getElementById('sub').textContent='Stock, expiry, cold chain and compliance in one place'});
await cur([760,520]);await W(800);
// screencast
const cdp=await ctx.newCDPSession(s);const frames=[];
cdp.on('Page.screencastFrame',e=>{frames.push({t:e.metadata.timestamp,d:e.data});cdp.send('Page.screencastFrameAck',{sessionId:e.sessionId}).catch(()=>{})});
await cdp.send('Page.startScreencast',{format:'jpeg',quality:92,maxWidth:2160,maxHeight:2160,everyNthFrame:1});
const T0=Date.now()/1000;
// S1 dashboard 0-2.4
await W(900);await cur(await navR('Temp Log'));await W(1300);
// S2 temp log 2.4-6.0
await clickNav('Temp Log');await cap('Catch every <em>out-of-range</em> reading','Log fridge temps with a required action note');await W(500);
await cur(await btnR('Log reading'));await W(750);await clickBtn('Log reading');await W(450);
const ci=A.getByLabel('Current',{exact:false}).first();const cr=await ci.evaluate(e=>{const r=e.getBoundingClientRect();return [r.x+60,r.y+r.height/2]});
await cur(cr);await zoom(1.3,600,380);await W(650);await s.evaluate(()=>S.click());await ci.focus();await ci.pressSequentially('9.1',{delay:110});await W(1050);
// S3 expiry 6.0-8.6
await zoom(1,0,0);await A.evaluate(()=>{const c=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()=='Cancel');c&&c.click()});
await cur(await navR('Expiry'));await W(550);await clickNav('Expiry');await cap('Never miss an <em>expiry</em>','Every lot sorted, the oldest flagged “Use first”');await W(300);
const uf=await box(`(()=>{const e=[...document.querySelectorAll('#view *')].find(x=>x.children.length==0&&/Use first/.test(x.textContent));const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()`);
await cur(uf);await zoom(1.28,560,600);await W(1700);
// S4 themes 8.6-11.2
await zoom(1,0,0);await cur(await navR('Command Center'));await W(350);await clickNav('Command Center');await cap('4 colours + <em>dark mode</em>','Pick the look that suits your clinic');await cur([980,140]);await W(600);
for(const a of ['plum','navy','wine']){await A.evaluate(a=>document.documentElement.dataset.accent=a,a);await W(480);}
await A.evaluate(()=>{document.documentElement.dataset.accent='pine';document.documentElement.dataset.theme='dark'});await W(650);
// S5 phone 11.2-13.2
await cap('Works on <em>phone &amp; tablet</em>','Same app, responsive layout');
await s.evaluate(()=>{for(const id of ['win','lb'])document.getElementById(id).style.transform='translateX(-50px)';document.getElementById('ph').classList.add('in')});await W(800);
await M.evaluate(()=>{const els=[document.scrollingElement,...document.querySelectorAll('main,#view,.main')];for(const e of els)if(e&&e.scrollHeight>e.clientHeight+50){e.scrollTo({top:420,behavior:'smooth'});break}});await W(1200);
// End 13.2-15
await s.evaluate(()=>{document.getElementById('end').classList.add('in');document.getElementById('cap').style.opacity=0});await W(2100);
await cdp.send('Page.stopScreencast');
console.log('frames',frames.length,'span',(frames.at(-1).t-frames[0].t).toFixed(2),'T0',T0,frames[0].t);
fs.rmSync('fr',{recursive:true,force:true});fs.mkdirSync('fr');
let L='';const st=frames[0].t;
frames.forEach((x,i)=>{const n=`fr/${String(i).padStart(5,'0')}.jpg`;fs.writeFileSync(n,Buffer.from(x.d,'base64'));const d=(i<frames.length-1?frames[i+1].t:x.t+.1)-x.t;L+=`file '${n}'\nduration ${d.toFixed(4)}\n`;});
L+=`file 'fr/${String(frames.length-1).padStart(5,'0')}.jpg'\n`;fs.writeFileSync('list.txt',L);
await b.close();})();
