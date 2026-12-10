const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [f,w,h,s] of [["mock_a_helm_console",2000,1300,1],["mock_b_tactical",2000,1300,1],["mock_c_command_dock",2000,1300,1],["mock_a_helm_console",1366,768,1]]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:s});
 await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.screenshot({path:`${f}_${w}x${h}.png`});await p.close();}
await b.close();})();
