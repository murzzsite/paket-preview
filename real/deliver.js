const pp=require("../../node_modules/puppeteer"),path=require("path"),{spawn,execSync}=require("child_process"),url=require("url");
const page=url.pathToFileURL(path.join(__dirname,'v2','sdacha.html')).href;
(async()=>{const b=await pp.launch({headless:"new"}),p=await b.newPage();
const prep=async()=>{await p.evaluate(async()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');await Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))})};
// PDF
await p.goto(page,{waitUntil:"load",timeout:90000});await prep();await p.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));
await p.pdf({path:path.join(__dirname,'v2','papka.pdf'),format:'A4',printBackground:true,margin:{top:'10mm',bottom:'10mm',left:'10mm',right:'10mm'},timeout:120000});
// видеоразбор
await p.setViewport({width:400,height:712,deviceScaleFactor:1.8});await p.goto(page,{waitUntil:"load",timeout:90000});await prep();
await p.evaluate(()=>{document.documentElement.style.scrollBehavior='auto';const c=document.createElement('div');c.id='cap';c.style.cssText='position:fixed;left:10px;right:10px;bottom:14px;z-index:99;background:#0a2540;color:#fff;border-radius:16px;padding:14px 16px;font:600 19px/1.35 system-ui;box-shadow:0 8px 30px rgba(0,0,0,.35)';document.body.appendChild(c)});
const find=async t=>p.evaluate(t=>{const h=[...document.querySelectorAll('h1,h2,h3')].find(e=>e.textContent.includes(t));return h?h.getBoundingClientRect().top+scrollY-60:0},t);
const plan=[[null,'Это ваша страница: здесь всё, что мы сделали. Покажу за минуту.',6],['Содержание','Вверху содержание: нажимайте на нужный пункт.',6],['Разбор соцсети','Начните отсюда: описание сообщества и закреп. Скопировать и вставить, 10 минут.',8],['Ответы на заявки','Когда пишет клиент, берите готовый ответ под его вопрос.',7],['Отзывы: плакат','Плакат с QR распечатайте и отдавайте после монтажа.',7],['12 постов','12 постов: картинка и текст рядом. Публикуйте через день.',8],['Съёмочный лист','Снимите на телефон по этому списку, мы всё оформим.',7],['Реклама: Яндекс Директ','Объявления и фразы для рекламы уже написаны.',6],['Папка клиента','Всё это есть одним PDF. Вопросы пишите в чат, ответим там.',6]];
const ff=execSync('python -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())"').toString().trim();
const FPS=12;const x=spawn(ff,['-y','-loglevel','error','-f','image2pipe','-r',String(FPS),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-vf','scale=720:-2','-movflags','+faststart',path.join(__dirname,'v2','razbor.mp4')],{stdio:['pipe','inherit','inherit']});
let cur=0;
for(const [t,cap,sec] of plan){const y=t?await find(t):0;if(t&&!y)console.log('нет раздела',t);await p.evaluate(c=>document.getElementById('cap').textContent=c,cap);
 const n=sec*FPS,move=Math.round(FPS*1.2);let last;
 for(let i=0;i<n;i++){if(i<=move||!last){const k=Math.min(1,i/move),e=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;await p.evaluate(v=>scrollTo(0,v),cur+(y-cur)*e);last=await p.screenshot({type:'jpeg',quality:85})}
  else if(i===move+Math.round(FPS*2.5)){await p.evaluate(()=>scrollBy(0,220));last=await p.screenshot({type:'jpeg',quality:85})}
  if(!x.stdin.write(last))await new Promise(r=>x.stdin.once('drain',r))}
 cur=await p.evaluate(()=>scrollY)}
x.stdin.end();await new Promise(r=>x.on('close',r));await b.close();console.log('ok')})();
