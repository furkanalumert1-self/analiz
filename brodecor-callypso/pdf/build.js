// Renders brodecor-pdf.html to a 6-page 16:9 PDF and PNG previews.
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});
await p.goto('file://'+path.join(__dirname,'brodecor-pdf.html'));await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:path.join(__dirname,'..','site','Brodecor_Callypso_On_Calisma.pdf'),width:'1280px',height:'720px',printBackground:true});
const n=await p.$$eval('.page',e=>e.length);
for(let i=0;i<n;i++){await p.evaluate(i=>window.scrollTo(0,i*720),i);await p.screenshot({path:`/tmp/claude-0/s/584589873855/scratchpad/bpg${i+1}.png`});}
// overflow check
console.log(await p.$$eval('.page',ps=>ps.map((pg,i)=>{const r=pg.getBoundingClientRect();let o=[];pg.querySelectorAll('.in > *, .card, .fc, .mail').forEach(e=>{const q=e.getBoundingClientRect();if(q.bottom>r.bottom-62)o.push(e.className+':'+Math.round(q.bottom-r.top))});return (i+1)+' '+o.join(',')})));
await b.close()})();
