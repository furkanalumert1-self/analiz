const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+__dirname+'/orjin-pdf.html',{waitUntil:'networkidle'});
// overflow check
const ov=await p.$$eval('.page',ps=>ps.map((x,i)=>{const f=x.querySelector('.foot').getBoundingClientRect().top;const last=[...x.children].filter(c=>!c.classList.contains('foot')).pop().getBoundingClientRect().bottom;return [i+1,Math.round(f-last)]}));
console.log('gap above footer px',ov);
await p.pdf({path:'../site/Orjin_Deri_Callypso_On_Calisma.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});
await b.close();})();
