const pp=require("C:/Users/Administrator/Desktop/Clode/node_modules/puppeteer");const path=require("path");
(async()=>{const b=await pp.launch();const p=await b.newPage();await p.setViewport({width:752,height:900,deviceScaleFactor:2});
await p.goto(require("url").pathToFileURL(path.resolve(__dirname,"t2.html")).href,{waitUntil:"networkidle0"});
await p.screenshot({path:path.resolve(__dirname,"paket-vse2.png"),fullPage:true});await b.close()})();
