const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1440,height:900},deviceScaleFactor:2});
const base='https://callypsoagent-callypso-export-agent.vercel.app';
for(const [u,n] of [['/talepler?id=TLP-1042','talepler'],['/onaylar?id=ONY-301','onaylar'],['/teklifler','teklifler']]){
 await p.goto(base+u,{waitUntil:'networkidle'});await p.screenshot({path:n+'.png',clip:{x:256,y:0,width:1184,height:760}});}
await b.close();})();
