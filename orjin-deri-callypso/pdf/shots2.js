const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:1500},deviceScaleFactor:2});
await p.goto('https://callypsoagent-callypso-export-agent.vercel.app/teklifler',{waitUntil:'networkidle'});
const h=await p.evaluate(()=>document.body.scrollHeight);console.log(h);
await p.screenshot({path:'takip.png',clip:{x:256,y:658,width:1184,height:200}});
await b.close();})();
