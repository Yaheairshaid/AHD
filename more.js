(()=>{
const P=s=>s.trim().split('\n').map(l=>l.split('|'));
let S={xp:0,streak:0,day:'',today:0};try{S=Object.assign(S,JSON.parse(localStorage.getItem('stats')))}catch(e){}
const key=d=>new Date(Date.now()-d*864e5).toDateString();
const bar=document.createElement('section');$('view').before(bar);
function stats(){if(S.day!==key(0)){S.today=0;if(S.day!==key(1))S.streak=0}
const badge=S.xp>=5000?'👑 أسطورة':S.xp>=2000?'💎 محترف':S.xp>=500?'🥇 متقدم':'🌱 مبتدئ';
bar.innerHTML=`<b>🔥 ${S.streak} يوم | ⚡ ${S.xp} XP | ${badge}</b><br>هدف اليوم: ${Math.min(S.today,20)}/20 ${S.today>=20?'✅':''}<div id="prog"><i style="width:${Math.min(S.today*5,100)}%"></i></div>`}
document.addEventListener('click',e=>{const b=e.target.closest('.opt');if(!b||b.classList.contains('no'))return;stats();if(S.day!==key(0)){S.streak++;S.day=key(0)}S.xp+=10;S.today++;if(S.today===20)party();try{localStorage.setItem('stats',JSON.stringify(S))}catch(x){}stats()});
let fx=0;const FX=['✨ بدون','❄️ ثلج','🌧️ مطر'];
const fb={};
setInterval(()=>{if(!fx||document.hidden)return;const s=document.createElement('span');s.className='fall';s.textContent=fx===1?'❄':'💧';s.style.left=Math.random()*95+'vw';s.style.animationDuration=fx===1?'5s':'1.2s';document.body.append(s);setTimeout(()=>s.remove(),5000)},220);
document.head.insertAdjacentHTML('beforeend','<style>header{background:linear-gradient(135deg,#4b32a8,#8a3fb8);color:#fff}.units button:nth-child(odd){border-radius:2rem .6rem}.units button:nth-child(even){border-radius:.6rem 2rem}button:active{transform:scale(.96)}.fall{z-index:20;color:#5aa9e6}</style>');
const UNSEEN=[
['A small change','Rami used to leave his homework until late at night. He often felt tired at school. Last month, he started making a short list every afternoon. Now he finishes the most difficult task first and takes a ten-minute break after it. He still has busy days, but he sleeps better and feels more confident.',`Why was Rami often tired?|He did homework late|He played football|He woke up to work
What does he do first now?|the most difficult task|the easiest task|a long break
The word “confident” is closest to …|sure|sleepy|angry`],
['A library on wheels','In some villages, children live far from any library. A teacher called Mariam decided to fill an old van with books. Every Thursday she drives it to a different village. At first only a few children came. Today, many of them wait for her, and some older students help her to read stories to the younger ones.',`What problem did Mariam see?|Libraries were far away|Schools were closed|Books were too new
When does she drive the van?|every Thursday|every day|once a year
The word “them” refers to …|children|books|villages`],
['Learning by mistakes','Many students are afraid of speaking English because they might make mistakes. However, mistakes show what we still need to learn. A student who speaks for five minutes a day, even badly at first, usually improves faster than one who waits until every sentence is perfect.',`What is the main idea?|Practise even if you make mistakes|Never speak until you are perfect|Mistakes stop learning
Why are many students afraid?|They might make mistakes|They have no books|They speak too fast
The word “improves” means …|gets better|gets worse|stops`]];
window.UNSEEN=UNSEEN;const TIPS=[['قبل الدراسة','25 دقيقة دراسة ثم 5 راحة. ابدأ بالأصعب وأنت نشيط.'],['الكلمات','احفظ 8 كلمات يومياً داخل جمل، وراجعها بعد يوم ثم بعد أسبوع.'],['القواعد','ابحث عن الدليل أولاً، ثم الفاعل، ثم تأكد من المعنى.'],['القطعة','اقرأ الأسئلة أولاً، ثم العنوان، ثم ابحث عن الجواب في النص ولا تعتمد على ذاكرتك.'],['ضع دائرة','احذف الخيارين الأبعد، ولا تترك سؤالاً إذا لم يكن على الخطأ خصم.'],['التعبير','خطط دقيقتين، اكتب فقرات قصيرة، ثم افحص s والأزمنة والترقيم.'],['يوم الامتحان','نم جيداً، ووزع وقتك، واترك آخر 10 دقائق للمراجعة.']];
const MIST=[['He <s>go</s> goes. / She doesn’t <s>likes</s> like.','I <s>am knowing</s> know.'],['enjoy <s>to read</s> reading','decide <s>going</s> to go'],['I didn’t <s>went</s> go.','When I arrived, he had <s>leave</s> left.'],['He might <s>to come</s> come.','I will <s>going</s> go.']];
function list(title,html){$('view').innerHTML=`<h2>${title}</h2>${html}`;window.scrollTo(0,0)}
const tips=()=>list('🧭 كيف تدرس الإنجليزي',TIPS.map(([a,b])=>`<details open><summary>${a}</summary>${bdi(b)}</details>`).join(''));
function quiz(l,again){const v=$('view');let i=0,ok=0;const bad=[];
function show(){const[q,a,b,c]=l[i];v.innerHTML=`<section><div id="prog"><i style="width:${i/l.length*100}%"></i></div>${i+1}/${l.length} | ✔ ${ok}<h2 class="en">${q}</h2><div id="opts"></div></section>`;
mix([a,b,c]).forEach(x=>{const e=btn($('opts'),x,()=>{$('opts').querySelectorAll('button').forEach(o=>{o.disabled=true;if(o.textContent===a)o.classList.add('ok')});if(x===a){ok++;beep([523,784])}else{e.classList.add('no');bad.push([q,a]);beep([220,160])}
btn(v,i<l.length-1?'Next':'Result',()=>{if(++i<l.length)return show();v.innerHTML=`<section><h2>${ok}/${l.length} (${Math.round(ok/l.length*100)}%)</h2>${bad.length?'<b>راجع أخطاءك:</b>'+bad.map(([q,a])=>`<span class="en">${q.replace('___','<u>'+a+'</u>')}</span>`).join(''):'🏆 ممتاز!'}</section>`;if(ok/l.length>=.9)party();btn(v,'امتحان جديد',again)})},'opt')})}
show()}
function unseen(){list('🌍 قطع خارجية','');UNSEEN.forEach(([t,x,q])=>btn($('view'),t,()=>{list(t,`<section><p class="en">${x}</p></section>`);btn($('view'),'أسئلة ضع دائرة',()=>{const txt=`<details open><summary>النص</summary><p class="en">${x}</p></details>`;quiz(P(q),unseen);$('view').insertAdjacentHTML('afterbegin',txt)})},'level'))}
const wordQ=u=>mix(W.filter(x=>x.u===u)).slice(0,5).map(x=>[x.s,x.w,...mix(W.filter(o=>!near(o,x)&&o.p===x.p)).slice(0,2).map(o=>o.w)]);
function mock(sel){const make=()=>quiz(sel.flatMap(u=>[...mix(window.BANK[u]).slice(0,10),...wordQ(u),...mix(P(window.READ[u][1])).slice(0,3)]),make);make()}
function exams(){const sel=new Set([0]);const draw=()=>{list('🎓 امتحانات تجريبية (من تصميم التطبيق)','<section>اختر وحدة أو أكثر. لكل وحدة 10 قواعد و5 كلمات و3 على القطعة.<div class="row" id="pick"></div></section>');[0,1,2,3].forEach(u=>btn($('pick'),'Unit '+(u+1),()=>{sel.has(u)?sel.delete(u):sel.add(u);draw()}).setAttribute('aria-pressed',sel.has(u)));btn($('view'),'ابدأ الامتحان المختار',()=>sel.size&&mock([...sel]),'level');btn($('view'),'الامتحان العام (4 وحدات)',()=>mock([0,1,2,3]),'level')};draw()}
const prev=home;home=()=>{prev();const v=$('view');stats();
[...v.querySelector('.units').children].forEach((b,u)=>{const open=b.onclick;b.onclick=()=>{open();btn($('view'),'⚠️ أخطاء شائعة',()=>{list('⚠️ أخطاء شائعة: Unit '+(u+1),MIST[u].map(m=>`<section class="en">${m}</section>`).join(''))},'level')}});
btn(v,'🎓 الامتحانات التجريبية',exams,'level');btn(v,'🌍 قطع خارجية',unseen,'level');btn(v,'🧭 إرشادات ونصائح التوجيهي',tips,'level')};
$('home').onclick=home;home();
})();
