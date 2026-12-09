const puppeteer=require("../../node_modules/puppeteer"),path=require("path"),fs=require("fs"),{spawn,execSync}=require("child_process");
const url=f=>require("url").pathToFileURL(path.resolve(__dirname,f)).href;
(async()=>{fs.mkdirSync(path.join(__dirname,'obr'),{recursive:true});const b=await puppeteer.launch({headless:"new"}),p=await b.newPage();
for(const [k,[w,h]] of Object.entries(require('./_sizes.json'))){await p.setViewport({width:w,height:h});await p.goto(url(`_s_${k}.html`),{waitUntil:"networkidle0"});
const over=await p.evaluate(h=>document.body.scrollHeight-h,h);if(over>2)console.log('over',k,over);await p.screenshot({path:path.join(__dirname,`obr/${k}.jpg`),type:'jpeg',quality:86})}
const ff=execSync('python -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())"').toString().trim();
for(const [name,W,H] of [['rolik-v',720,1280],['rolik-h',1280,720]]){
await p.goto('about:blank');await p.setViewport({width:W,height:H});
const slides=[['Балкон всё ещё холодный склад?',''],['Остеклим, утеплим, отделаем','Остекление от 60 000 ₽'],['Расчёт по фото','Санкт-Петербург'],['Напишите «расчёт»','okolo-balkona.ru']];
await p.setContent(`<meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;800&display=swap" rel="stylesheet"><style>body{margin:0;width:${W}px;height:${H}px;overflow:hidden;font-family:Onest;background:#123f36;color:#fff}
.s{position:absolute;inset:0;padding:${H>W?'150px 60px':'90px'};opacity:0}h1{font-size:${H>W?86:80}px;margin:0;line-height:1.08;letter-spacing:-.03em;max-width:${H>W?600:700}px}p{font-size:36px;color:#ffc93c;margin-top:26px;max-width:640px}
#w{position:absolute;right:${H>W?60:70}px;bottom:${H>W?110:90}px;width:${H>W?600:420}px;height:${H>W?520:420}px;display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:14px;background:#fff;border-radius:10px}#w i{background:linear-gradient(135deg,#bfe3f2 45%,#e9f7fc 46%,#bfe3f2 62%);transform-origin:left}</style>
<div id="w"><i></i><i></i><i></i></div>`+slides.map(s=>`<div class="s"><h1>${s[0]}</h1><p>${s[1]}</p></div>`).join(''),{waitUntil:"networkidle0"});
await p.evaluate(()=>document.fonts.ready);
const x=spawn(ff,['-y','-loglevel','error','-f','image2pipe','-r','25','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',path.join(__dirname,name+'.mp4')],{stdio:['pipe','inherit','inherit']});
for(let n=0;n<300;n++){await p.evaluate(t=>{const D=3,e=v=>1-Math.pow(1-Math.min(1,Math.max(0,v)),3);
document.querySelectorAll('.s').forEach((s,i,a)=>{const l=t-i*D;s.style.opacity=l<0||(i<a.length-1&&l>D)?0:1;[...s.children].forEach((c,k)=>{const q=e((l-k*.35)/.6);c.style.opacity=q*(i<a.length-1?e((D-l)/.3):1);c.style.transform=`translateY(${(1-q)*50}px)`})});
document.querySelectorAll('#w i').forEach((c,k)=>c.style.transform=`scaleX(${e((t-.2-k*.25)/.9)})`)},n/25);
const j=await p.screenshot({type:'jpeg',quality:90});if(!x.stdin.write(j))await new Promise(r=>x.stdin.once('drain',r));if(n==200)fs.writeFileSync(path.join(__dirname,`_${name}.jpg`),j)}
x.stdin.end();await new Promise(r=>x.on('close',r))}
await p.setViewport({width:390,height:844});await p.goto(url('obrazcy.html'),{waitUntil:"load"});console.log('w',await p.evaluate(()=>document.documentElement.scrollWidth));
await b.close()})();
