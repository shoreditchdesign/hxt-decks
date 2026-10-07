import {chromium} from 'playwright-core';
import {existsSync, readdirSync} from 'node:fs';
import {homedir} from 'node:os';
// Use the newest cached headless shell if this playwright-core wants a build that isn't downloaded.
let executablePath;
if (!existsSync(chromium.executablePath())) {
  const cache = homedir() + '/Library/Caches/ms-playwright';
  const shell = readdirSync(cache).filter(d => d.startsWith('chromium_headless_shell-')).sort().pop();
  if (shell) executablePath = `${cache}/${shell}/chrome-headless-shell-mac-arm64/chrome-headless-shell`;
}
const [,,file,out]=process.argv;
const b=await chromium.launch({headless:true, executablePath}); const p=await b.newPage({viewport:{width:1600,height:1100}});
const errs=[]; p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+file); await p.waitForTimeout(1500);
const n=await p.$$eval('.slide',s=>s.length);
const over=[];
for(let i=0;i<n;i++){
  await p.evaluate(i=>{document.querySelectorAll('.slide').forEach((s,j)=>s.classList.toggle('active',j===i)); const v=document.querySelector('.dc-viewport'); v.style.transition='none'; v.style.transform='none';},i);
  const el=(await p.$$('.slide'))[i];
  const bad=await el.evaluate(s=>{const r=s.getBoundingClientRect();const o=[];s.querySelectorAll('*').forEach(e=>{if(e.closest('.notes'))return;const q=e.getBoundingClientRect();if(q.width&&(q.bottom>r.bottom-108 && !e.closest(".slide-footer") && !e.classList.contains("slide-footer")||q.right>r.right+1))o.push(e.className+':'+Math.round(q.bottom-r.bottom))});return o.slice(0,3)});
  if(bad.length) over.push([i+1,bad]);
  await el.screenshot({path:`${out}/s${String(i+1).padStart(2,'0')}.png`});
}
console.log(n,'slides; errs',errs); console.log('overflow',JSON.stringify(over));
await b.close();
