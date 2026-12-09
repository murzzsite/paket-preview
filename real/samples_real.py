# Образцы пакетов на реальном брифе: «Около балкона», СПб (okolo-balkona.ru).
import qrcode
qrcode.make('https://okolo-balkona.ru',border=2).save('_qr.png')
G,Y,I='#123f36','#ffc93c','#10201c'
BASE=f'''<meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;600;800&display=swap" rel="stylesheet"><style>*{{margin:0;padding:0;box-sizing:border-box}}body{{font-family:Onest;color:{I};overflow:hidden}}
h1{{letter-spacing:-.03em;line-height:1.04}}.g{{background:{G};color:#fff}}.y{{background:{Y}}}.w{{background:#f6f8f6}}
.win{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:14px;background:#fff;border:6px solid {G};border-radius:8px}}.win i{{display:block;background:linear-gradient(135deg,#bfe3f2 45%,#e9f7fc 46%,#bfe3f2 62%);border:5px solid {G}}}</style>'''
def win(w,h,extra=''):return f'<div class="win" style="width:{w}px;height:{h}px;{extra}"><i></i><i></i><i></i></div>'
S={}
def add(name,w,h,body):S[name]=(w,h,BASE+body)

# соцсеть
add('cover',1590,530,f'<div class="g" style="height:530px;padding:80px 90px;display:flex;justify-content:space-between;align-items:center"><div><h1 style="font-size:78px">Тёплый балкон<br>вместо холодного</h1><p style="font-size:36px;margin-top:26px;color:{Y}">Санкт-Петербург · остекление от 60 000 ₽</p></div>{win(420,340)}</div>')
add('avatar',600,600,f'<div class="y" style="height:600px;display:grid;place-items:center">{win(380,330)}</div>')
icons=['Цены','Работы','Расчёт','Отзывы']
add('icons',1000,260,'<div class="w" style="height:260px;display:flex;justify-content:space-around;align-items:center">'+''.join(f'<div class="g" style="width:210px;height:210px;border-radius:50%;display:grid;place-items:center;font-size:38px;font-weight:600">{t}</div>' for t in icons)+'</div>')
POSTS=[('Сколько стоит остеклить балкон','Остекление от 60 000 ₽, отделка от 50 000 ₽. Точную сумму называем после расчёта по вашим размерам и фото.'),
('Как мы считаем балкон','Сначала смотрим балкон: размеры, плиту, стены. И спрашиваем, зачем он вам: хранить, пить кофе или работать.'),
('Холодный или тёплый?','Холодное остекление защищает от дождя и пыли, тёплое делает балкон частью комнаты. Напишите, как будете им пользоваться, подскажем.'),
('Почему зимой холодно','Холод идёт через стекло, плиту и стыки. Утепляют все три места, а не только окна.'),
('Что входит в цену','Остекление от 60 000 ₽, отделка от 50 000 ₽. Итог зависит от размера и от того, тёплый балкон или холодный.'),
('Дорого?','Сумма сильно зависит от того, холодное нужно остекление или тёплое. Пришлите фото, посчитаем варианты.'),
('Фото балкона на расчёт','Пришлите фото и размеры, ответим с вариантами и суммой.'),
('5 вопросов подрядчику','Что входит в цену? Кто вывозит мусор? Из чего утепление? Когда монтаж? Задайте их любому подрядчику, и нам тоже.'),
('Конденсат на стекле','Обычно виноваты влажность и слабое проветривание, иногда монтаж. Приоткрывайте окно на пару минут несколько раз в день.'),
('Балкон как кабинет','Нужны тёплое остекление, отделка и розетки. Розетки продумайте до отделки, не после.'),
('Когда заказывать','Не ждите холодов: заранее проще выбрать удобный день и успеть до зимы.'),
('Запросите расчёт','Санкт-Петербург. Напишите в сообщения слово «расчёт» и пришлите фото балкона.')]
for n,(t,_) in enumerate(POSTS[:4],1):
    cls=['g','y','w','g'][n-1]
    add(f'post{n}',1080,1080,f'<div class="{cls}" style="height:1080px;padding:90px;display:flex;flex-direction:column;justify-content:space-between"><h1 style="font-size:104px">{t}</h1><div style="display:flex;justify-content:space-between;align-items:flex-end">{win(480,380)}<p style="font-size:34px">Санкт-<br>Петербург</p></div></div>')
for n,(a,b) in enumerate([('Балкон, на котором<br>ничего не хранят,<br>кроме кофе','g'),('Расчёт по фото','y'),('Напишите<br>«расчёт»','w')],1):
    add(f'story{n}',1080,1920,f'<div class="{b}" style="height:1920px;padding:160px 90px;display:flex;flex-direction:column;justify-content:space-between"><h1 style="font-size:110px">{a}</h1>{win(900,800)}<p style="font-size:46px">Остекление и отделка · Санкт-Петербург</p></div>')
# отзывы, листовка
add('plakat',1240,1754,f'<div style="height:1754px;padding:130px;text-align:center"><h1 style="font-size:110px">Понравился балкон?</h1><p style="font-size:52px;margin:40px 0 70px">Наведите камеру и оставьте отзыв.<br>Это займёт минуту.</p><img src="_qr.png" style="width:720px">{win(600,300,"margin:70px auto 0")}</div>')
add('listovka',1240,1754,f'<div class="g" style="height:1754px;padding:110px"><h1 style="font-size:118px">Остеклим и утеплим балкон</h1><p style="font-size:50px;margin:44px 0;color:{Y}">Тёплый балкон вместо холодного</p>{win(1020,460)}<div style="font-size:54px;line-height:1.7;margin-top:50px">Остекление от 60 000 ₽<br>Отделка от 50 000 ₽</div><div style="display:flex;gap:40px;align-items:center;margin-top:50px"><img src="_qr.png" style="width:300px"><p style="font-size:42px">Санкт-Петербург<br>Цены и заявка на сайте</p></div></div>')
add('avito',1200,900,f'<div class="y" style="height:900px;padding:70px"><h1 style="font-size:96px">Остекление балкона<br>от 60 000 ₽</h1><p style="font-size:40px;margin:24px 0 44px">Тёплое остекление и отделка · Санкт-Петербург</p>{win(1060,440)}</div>')
add('vk',1080,607,f'<div class="g" style="height:607px;padding:60px;display:flex;gap:40px;align-items:center"><div><h1 style="font-size:66px">Тёплый балкон за один сезон</h1><p style="font-size:32px;margin-top:24px;color:{Y}">Остекление и отделка<br>Санкт-Петербург</p></div>{win(380,380,"flex:none")}</div>')
# прайс
rows=[('Остекление балкона','от 60 000 ₽'),('Отделка балкона','от 50 000 ₽')]
add('price',1240,1754,f'<div class="g" style="padding:90px 100px"><h1 style="font-size:86px">Прайс и условия</h1><p style="font-size:38px;margin-top:20px;color:{Y}">Остекление и отделка балконов · Санкт-Петербург</p></div><div style="padding:60px 100px;font-size:40px">'+''.join(f'<div style="display:flex;justify-content:space-between;padding:28px 0;border-bottom:2px solid #d5ddd9"><span>{a}</span><b>{b}</b></div>' for a,b in rows)+'<h1 style="font-size:52px;margin:70px 0 24px">Как заказать</h1><p style="line-height:1.7">1. Напишите «расчёт» и пришлите фото балкона.<br>2. Получите варианты и сумму.<br>3. Выберите: холодное или тёплое.<br>4. Договор и монтаж.</p><p style="margin-top:80px;font-size:30px;color:#5a6b66">Цены начальные. Точная сумма после расчёта по размерам.</p></div>')
import json;json.dump({k:v[:2] for k,v in S.items()},open('_sizes.json','w'))
for k,(w,h,html) in S.items():open(f'_s_{k}.html','w',encoding='utf-8').write(html)

def img(*n,cls=''):return f'<div class="row {cls}">'+''.join(f'<a href="obr/{x}.jpg" target="_blank"><img src="obr/{x}.jpg" alt="" loading="lazy"></a>' for x in n)+'</div>'
def h3(t):return f'<h3>{t}</h3>'
def txt(*t):return ''.join(f'<div class="msg">{x}</div>' for x in t)
body='<h2 id="p1">Старт, 5 000 ₽</h2>'
body+=h3('Разбор соцсети')+txt('<b>Что мешает написать:</b> в описании нет города и услуги, цены не названы, непонятно, куда писать.','<b>Новое описание:</b> Остекление, утепление и отделка балконов. Санкт-Петербург. Остекление от 60 000 ₽, отделка от 50 000 ₽. Напишите «расчёт».','<b>Закреп:</b> Здравствуйте! Зимой на балконе холодно? Остекляем, утепляем и отделываем балконы в Санкт-Петербурге. Остекление от 60 000 ₽, отделка от 50 000 ₽. Напишите «расчёт» и пришлите фото балкона.')
body+=h3('Ответы на заявки')+txt('<b>«Сколько стоит?»</b> Остекление от 60 000 ₽, отделка от 50 000 ₽. Точнее скажу по фото и размерам. В каком вы районе?','<b>«Дорого»</b> Понимаю. Давайте посмотрим, что именно нужно: холодное или тёплое, с отделкой или без. От этого сумма заметно меняется. Для чего вам балкон?','<b>«Я подумаю»</b> Конечно. Пришлите фото балкона, пришлём два варианта с суммами, чтобы было с чем сравнить.','<b>Пропал</b> Здравствуйте! Вы спрашивали про балкон. Ещё актуально? Можно просто ответить «да» или «позже».')
body+=h3('Карточка для карт')+txt('<b>Рубрика:</b> остекление балконов и лоджий.<br><b>Описание:</b> Остекляем, утепляем и отделываем балконы в Санкт-Петербурге. Остекление от 60 000 ₽, отделка от 50 000 ₽. Расчёт по фото.')
body+=h3('Плакат для отзывов и два ответа из десяти')+img('plakat',cls='one')+txt('<b>На хороший отзыв:</b> Спасибо! Рады, что балкон пригодился. Если что-то понадобится подрегулировать, пишите.','<b>На плохой:</b> Спасибо, что написали. Хотим разобраться: пришлите, пожалуйста, адрес и фото в сообщения.')
body+='<h2 id="p2">Стандарт, 7 500 ₽</h2><p>Всё из «Старта», а также:</p>'
body+=h3('Обложка, аватар, значки разделов')+img('cover',cls='one')+img('avatar','icons')
body+=h3('12 постов: первые 4 с картинками')+img('post1','post2','post3','post4')+'<details><summary>Тексты и дни всех 12 постов</summary>'+txt(*[f'<b>День {1+i*5//2}. {t}</b><br>{d}' for i,(t,d) in enumerate(POSTS)])+'</details>'
body+=h3('Три сторис для бота')+img('story1','story2','story3')
body+=h3('Прайс в PDF')+img('price',cls='one')
body+=h3('Скрипт холодного сообщения')+txt('Здравствуйте! Мы остекляем и утепляем балконы в Санкт-Петербурге. У ваших клиентов после ремонта часто остаётся вопрос про холодный балкон. Можем считать им стоимость по фото. Интересно обсудить условия?')
body+=h3('Отчёт на 30-й день (цифры для примера)')+txt('Посещений сайта: 140. Заявок с формы: 3. Вышло статей: 4.<br>Чаще всего читают про цену остекления. Следующий шаг: добавить на сайт 5 фото ваших работ.')
body+='<h2 id="p3">Максимум, 10 000 ₽</h2><p>Всё из «Стандарта», а также:</p>'
body+=h3('Ролики: вертикальный и горизонтальный, без звука')+'<div class="row"><video src="rolik-v.mp4" controls playsinline preload="metadata"></video><video src="rolik-h.mp4" controls playsinline preload="metadata"></video></div>'
body+=h3('Реклама: Директ, ВК, Авито')+img('vk','avito')+txt('<b>Директ.</b> Заголовок: Остекление балконов в Санкт-Петербурге. Текст: Тёплый балкон вместо холодного. Расчёт по фото. От 60 000 ₽.<br><b>Фразы:</b> остекление балкона спб; утепление балкона цена; отделка балкона спб.','<b>ВК.</b> Балкон всё ещё холодный склад? Остеклим, утеплим, отделаем. Остекление от 60 000 ₽. Напишите «расчёт».')
body+=h3('Листовка с QR')+img('listovka',cls='one')
body+=h3('Партнёры и площадки (виды; под город подбираем конкретные)')+txt('Ремонтные бригады · дизайнеры интерьера · риэлторы · УК и ТСЖ · чаты жильцов новостроек · приёмщики квартир · кухонные салоны · мастера натяжных потолков · электрики · дачные товарищества','<b>Сообщение бригаде:</b> Здравствуйте! Мы производим окна и стеклим балконы. Вы делаете ремонт, мы можем брать балконную часть, а условия за приведённых клиентов обсудим. Интересно?')
body+=h3('Ваша база: звонок и сообщения')+txt('<b>Звонок:</b> Здравствуйте, это «Около балкона», мы делали вам балкон. Как он зимой, тепло? Если нужна отделка или соседям нужен балкон, посчитаем по фото.','<b>1.</b> Как ваш балкон после монтажа? Если что-то не так, напишите.<br><b>2.</b> Отделка балкона от 50 000 ₽, если ещё не делали. Пришлите фото, посчитаем.<br><b>3.</b> Если вашим соседям нужен балкон, дайте им наш контакт. Будем благодарны.')
body+=h3('Через 30 дней')+txt('Посмотрели сайт и соцсеть ещё раз. Предлагаем: поставить фото работ первым экраном, вынести цену «от 60 000 ₽» на первый экран, обновить закреп под зиму. Напишите «это всё» со своими пожеланиями, внесём разом.')
body+=h3('Чего нет в этом образце')+txt('Перенос на домен и SEO-настройка, статьи блога, Распаковка и Рекомендации, презентация: это делается уже на сайте клиента. Конкретные партнёры и Telegram-каналы подбираются под город, здесь показаны только виды партнёров. Лента свежих заказов в пакет не входит.')
open('obrazcy.html','w',encoding='utf-8').write(f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Образцы по пакетам</title><style>
body{{margin:0 auto;max-width:720px;padding:16px;font:16px/1.55 system-ui,sans-serif;color:#10201c;background:#fff}}h1{{font-size:24px;line-height:1.2}}h2{{background:#1d4ed8;color:#fff;border-radius:12px;padding:14px 18px;margin:36px 0 8px;font-size:22px}}h3{{font-size:17px;margin:24px 0 8px}}
.msg{{background:#f2f5f9;border-radius:12px;padding:12px 14px;margin:8px 0}}.row{{display:flex;gap:8px;overflow-x:auto;align-items:flex-start}}.row a,.row video{{flex:1 0 44%;min-width:0}}.row video{{max-width:100%;border-radius:10px;flex-basis:30%}}.row img{{width:100%;border-radius:10px;border:1px solid #dde3ea;display:block}}.one a{{flex:0 1 100%}}.one img[src*=plakat],.one img[src*=price],.one img[src*=listovka]{{max-width:420px;margin:0 auto}}nav a{{margin-right:14px}}summary{{cursor:pointer;color:#1d4ed8;margin-top:8px}}</style></head><body>
<h1>Образцы по каждому пакету</h1><p>Реальный бриф: «Около балкона», остекление и отделка балконов в СПб для частных лиц. Телефона и фото работ в брифе нет, их подставим, когда клиент пришлёт.</p><nav><a href="#p1">Старт</a><a href="#p2">Стандарт</a><a href="#p3">Максимум</a></nav>{body}</body></html>''')
