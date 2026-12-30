(()=>{
const SU=['Ali|s','Sara|s','My brother|s','The teacher|s','He|s','She|s','They|p','We|p','My friends|p','The students|p','I|i','Omar|s','Lina|s','Ahmad|s','Rana|s','Yousef|s','Dana|s','Khaled|s','Nour|s','Hasan|s','Maya|s','Sami|s','Huda|s','Tariq|s','Salma|s','Adam|s','Leen|s','Zaid|s','Jana|s','Karim|s','Mahmoud|s','Reem|s','Faris|s','Amal|s','Bilal|s','Haya|s','Majd|s','Dima|s','Omar and Lina|p','Ahmad and Rana|p','Yousef and Dana|p','Khaled and Nour|p','Hasan and Maya|p','Sami and Huda|p','Tariq and Salma|p','Adam and Leen|p','Zaid and Jana|p'].map(x=>x.split('|'));
const VB=`play|playing|played|played|football
watch|watching|watched|watched|TV
study|studying|studied|studied|English
clean|cleaning|cleaned|cleaned|the room
cook|cooking|cooked|cooked|lunch
wash|washing|washed|washed|the car
paint|painting|painted|painted|the wall
fix|fixing|fixed|fixed|the bike
draw|drawing|drew|drawn|pictures
learn|learning|learnt|learnt|new words
read|reading|read|read|stories
write|writing|wrote|written|emails
check|checking|checked|checked|the answers
do|doing|did|done|the homework
visit|visiting|visited|visited|Grandma
make|making|made|made|a cake
carry|carrying|carried|carried|the bags
buy|buying|bought|bought|bread
take|taking|took|taken|photos
send|sending|sent|sent|the report
open|opening|opened|opened|the window
help|helping|helped|helped|Dad
call|calling|called|called|a friend
move|moving|moved|moved|the chairs
feed|feeding|fed|fed|the cat
water|watering|watered|watered|the plants
build|building|built|built|a model
sell|selling|sold|sold|old books
collect|collecting|collected|collected|the papers
prepare|preparing|prepared|prepared|dinner`.split('\n').map(x=>x.split('|'));
const third=b=>b==='do'?'does':/(ch|sh|x|s)$/.test(b)?b+'es':/[^aeiou]y$/.test(b)?b.slice(0,-1)+'ies':b+'s';
const Q=[[],[],[],[]],seen=new Set();
const add=(u,q,a,b,c,why)=>{q=q.replace(/([a-z,:] )(He|She|They|We|The|My)\b/g,(m,x,y)=>x+y.toLowerCase());q=q[0].toUpperCase()+q.slice(1);if(!seen.has(q+a)){seen.add(q+a);Q[u].push([q,a,b,c,why])}};
SU.forEach(([s,p])=>VB.forEach(([b,ing,past,pp,o],n)=>{
const one=p==='s',has=one?'has':'have',hasX=one?'have':'has',be=p==='i'?'am':one?'is':'are',was=p==='p'?'were':'was',wasX=p==='p'?'was':'were';
['every day','on Fridays','every week','on Sundays','every evening','every month','every morning','on Mondays','every Saturday','once a week','twice a week','every year','on Tuesdays','every summer','every night','every Thursday','every weekend','once a month'].forEach(t=>add(0,`${s} ___ ${o} ${t}.`,one?third(b):b,one?b:third(b),`${be} ${b}`,`${t} تدل على عادة: المضارع البسيط.`));
['right now','at the moment','now'].forEach(t=>add(0,`${s} ___ ${o} ${t}.`,`${be} ${ing}`,one?third(b):b,`${be} ${b}`,`${t} تدل على حدث جارٍ: المضارع المستمر.`));
add(0,`Great news! ${s} ___ ${o}.`,`${has} just ${pp}`,`${hasX} just ${pp}`,pp===b?`${has} just ${ing}`:`${has} just ${b}`,`just مع المضارع التام: ${has} + V3.`);
if(n<13)['for two hours','since 2 o’clock','all morning'].forEach(t=>add(0,`${s} ___ ${o} ${t} and the work isn’t finished yet.`,`${has} been ${ing}`,`${be} ${ing}`,`${has} been ${b}`,'مدة مستمرة حتى الآن: have/has been + ing.'));
['decided|to','agreed|to','promised|to','refused|to','offered|to','managed|to','wanted|to','would like|to','enjoyed|g','avoided|g','finished|g','kept|g','gave up|g','didn’t mind|g','didn’t feel like|g'].forEach(x=>{const[v,k]=x.split('|'),to=k==='to';add(1,`${s} ${v} ___ ${o}.`,to?`to ${b}`:ing,to?ing:`to ${b}`,b,`بعد ${v} نستخدم ${to?'to + المصدر':'الفعل مع ing'}.`)});
['is good at','is interested in','talked about','thought about'].forEach(v=>add(1,`${p==='i'?'My cousin':one?s:'Omar'} ${v} ___ ${o}.`,ing,`to ${b}`,b,'بعد حرف الجر نستخدم ing.'));
['yesterday','last night','two days ago','last week'].forEach(t=>{
add(2,`${s} ___ ${o} ${t}.`,past,`${has} ${pp}`,`${be} ${ing}`,`${t} وقت منتهٍ: الماضي البسيط.`);
add(2,`${s} didn’t ___ ${o} ${t}.`,b,past===b?third(b):past,ing,'بعد didn’t يأتي المصدر.')});
['the phone rang','the lights went out','someone knocked on the door','it started to rain'].forEach(e=>add(2,`While ${s} ___ ${o}, ${e}.`,`${was} ${ing}`,`${wasX} ${ing}`,`${has} been ${ing}`,`حدث مستمر قطعه حدث آخر: ${was} + ing.`));
if(p!=='i')['When I arrived','Before the guests came','By the time we got home'].forEach(t=>add(2,`${t}, ${s} ___ ${o}.`,`had already ${pp}`,`${has} already ${pp}`,`is already ${ing}`,'الحدث الأسبق في الماضي: had + V3.'));
['tomorrow', 'next Monday', 'next Friday'].forEach(t=>add(3,`It’s arranged: ${s} ___ ${o} ${t}.`,`${be} ${ing}`,past===b?`has ${pp}`:past,`${be} ${b}`,'ترتيب متفق عليه: المضارع المستمر.'));
['tonight', 'this evening', 'this weekend'].forEach(t=>add(3,`${s} ___ ${o} ${t}. That is the plan.`,`${be} going to ${b}`,`${be} going ${b}`,`${has} ${pp}`,'نية أو خطة: am/is/are going to + المصدر.'));
['later', 'this afternoon', 'next week'].forEach(t=>add(3,`I’m not sure, but ${s} ___ ${o} ${t}.`,`might ${b}`,`might to ${b}`,`might ${ing}`,'للاحتمال: might + المصدر.'));
['tomorrow', 'next Monday', 'next Friday'].forEach(t=>add(3,`It isn’t certain: ${s} ___ ${o} ${t}.`,`may not ${b}`,`may not to ${b}`,`not may ${b}`,'نفي الاحتمال: may not + المصدر.'));
add(3,`There’s no time, so ${s} probably ___ ${o} today.`,`won’t ${b}`,`didn’t ${b}`,`won’t ${ing}`,'probably won’t: توقّع أنه لن يحدث.');
['next year', 'one day', 'in the future'].forEach(t=>add(3,`I predict that ${s} ___ ${o} ${t}.`,`will ${b}`,`will to ${b}`,`will ${ing}`,'توقّع للمستقبل: will + المصدر.'));
}));
[['He was tired, so he stopped ___.','working','to work','work','stop + ing: توقف عن الفعل نفسه.'],['We were lost, so we stopped ___ the way.','to ask','asking','ask','stop to: توقف كي يفعل شيئاً آخر.'],['Remember ___ the letter while you are in town.','to post','posting','post','remember to: واجب عليك أن تفعله.'],['I remember ___ surprised when I heard the news.','feeling','to feel','feel','remember + ing: ذكرى حدثت.'],['They told us ___ too long on one task.','not to spend','to not spending','don’t spend','النفي: not قبل to.'],['On ___ at the hotel, please go to reception.','arrival','arrive','arriving at','عبارة on arrival: عند الوصول.'],['I don’t think it was an accident. He did it on ___.','purpose','duty','order','on purpose: عن قصد.']].forEach(x=>add(1,...x));
[['Look at those black clouds! It ___.','is going to rain','is raining tomorrow','rains','يوجد دليل أمامنا: going to.'],['Those bags look heavy. I ___ you carry them.','will help','help','am helped','عرض مساعدة: will.']].forEach(x=>add(3,...x));
window.BANK=Q;const total=Q.reduce((a,x)=>a+x.length,0);
const L=[null,
['to و ing',[['to + المصدر','بعد: want, ask, tell, decide, agree, promise, refuse, offer, manage','Experts advise us to break this habit.'],['الفعل + ing','بعد: enjoy, avoid, give up, feel like, mind, keep, finish، وبعد حروف الجر','Not many students enjoy revising.'],['like / love / hate','للمتعة غالباً + ing، أما would like / love / hate للرغبة + to','I’d love to come with you.'],['start / begin / continue','تقبل الشكلين دون فرق كبير','I started to feel / feeling worried.'],['stop و remember','المعنى يتغير: to لما ستفعله، و ing لما فعلته','Remember to eat. / I remember feeling stressed.'],['on + اسم','on time, on duty, on purpose, on business, on demand, on the way, on request, on arrival, on order','He did it on purpose.']]],
['أزمنة الماضي الثلاثة',[['الماضي البسيط: V2','حدث انتهى. الدلائل: yesterday, last, ago. النفي والسؤال بـ did + المصدر','I arrived late and went to bed.'],['الماضي المستمر: was/were + ing','حدث كان مستمراً عندما وقع حدث آخر. الدلائل: while, when, as','He fell while he was climbing.'],['الماضي التام: had + V3','الحدث الأسبق من حدثين في الماضي. الدلائل: already, before, after, by the time','I realised I had left the key inside.'],['البادئتان mis- و co-','mis- تعني خطأ، و co- تعني معاً','misunderstand, co-founder']]],
['الاحتمال والمستقبل',[['could / might / may','شيء ممكن. ولا نستخدم could للنفي في الاحتمال','He might not come.'],['درجات التأكد','will ثم will probably ثم may/might/could well ثم may/might/could ثم may/might not ثم probably won’t ثم won’t','She may well win.'],['will','إعلان، توقّع، عرض مساعدة، قرار الآن','I think I’ll go to bed.'],['going to','نية أو قرار سابق، أو توقّع بدليل','It’s going to fall.'],['المضارع المستمر للمستقبل','ترتيب متفق عليه','I’m meeting friends at the weekend.']]]];
const EN=x=>`<span class="en">${x}</span>`;
function game(u,mode,again){const v=$('view'),pool=mix(u<0?Q.flat():Q[u]);let i=0,ok=0,hearts=3,time=60,timer,over=false;
const end=()=>{if(over)return;over=true;clearInterval(timer);v.innerHTML=`<section><h2>🏁 أجبت ${ok} إجابة صحيحة من ${i}</h2></section>`;if(ok>=7)party();btn(v,'العب مرة أخرى',again)};
function show(){const[q,a,b,c,why]=pool[i];v.innerHTML=`<section><h2 id="st"></h2><h2 class="en">${q}</h2><div id="opts"></div><div id="fb" aria-live="polite"></div></section>`;status();
mix([a,b,c]).forEach(x=>{const e=btn($('opts'),x,()=>{const good=x===a;i++;$('opts').querySelectorAll('button').forEach(o=>{o.disabled=true;if(o.textContent===a)o.classList.add('ok')});
if(good){ok++;beep([523,659,784]);if(ok%5===0)party()}else{hearts--;e.classList.add('no');beep([220,160])}
status();$('fb').style.background=good?'var(--ok)':'var(--no)';$('fb').innerHTML=`<b>${good?'🎯 أحسنت!':'❌ ليست صحيحة'}</b>${EN(q.replace('___','<u>'+a+'</u>'))}السبب: ${bdi(why)}`;
const done=(mode===0&&i>=10)||(mode===1&&!hearts)||i>=pool.length;btn(v,done?'النتيجة':'التالي',()=>done?end():show())},'opt')})}
function status(){const e=$('st');if(e)e.textContent=mode===0?`📝 ${i}/10 | ✔ ${ok}`:mode===1?`${'❤️'.repeat(hearts)} | ✔ ${ok}`:`⏱️ ${time} | ✔ ${ok}`}
show();if(mode===2){const mine=v.firstChild;timer=setInterval(()=>{if(!document.getElementById('st')){clearInterval(timer);return}time--;status();if(time<=0)end()},1000)}}
function modes(v,u,back){[['📝 تدريب: 10 أسئلة',0],['❤️ تحدي القلوب الثلاثة',1],['⏱️ سباق 60 ثانية',2]].forEach(([t,m])=>btn(v,t,()=>{const go=()=>game(u,m,go);go()},'level'))}
function unit(u){head();const v=$('view'),[title,cards]=L[u];v.innerHTML=`<h2>الوحدة ${NM[u]}: ${title}</h2>`+cards.map(([h,d,e],k)=>`<details ${k?'':'open'}><summary>${bdi(h)}</summary>${bdi(d)}${EN(e)}</details>`).join('')+`<p>${Q[u].length.toLocaleString('en')} سؤال في هذه الوحدة</p>`;
modes(v,u);btn(v,`📚 كلمات الوحدة ${NM[u]}`,()=>words([u]),'level')}
const g1=unit1;unit1=()=>{g1();const v=$('view');v.insertAdjacentHTML('beforeend',`<h2>🎮 بنك الأسئلة: ${Q[0].length.toLocaleString('en')}</h2>`);modes(v,0)};
home=()=>{head();const v=$('view');v.innerHTML=`<section><b>🎯 ${total.toLocaleString('en')} سؤال «ضع دائرة» في القواعد</b></section><div class="units"></div>`;
['أزمنة المضارع','to و ing','أزمنة الماضي','الاحتمال والمستقبل'].forEach((t,u)=>btn(v.querySelector('.units'),`<b>${['📘','📗','📙','📕'][u]}</b>الوحدة ${NM[u]}<br><small>${bdi(t)}</small>`,u?()=>unit(u):unit1));
btn(v,'🌪️ كل القواعد متخربشة',()=>{const go=()=>game(-1,1,go);go()},'level');
btn(v,'🔀 كلمات عدة وحدات',()=>words([0,1,2,3]),'level')};
$('home').onclick=home;home();
})();
