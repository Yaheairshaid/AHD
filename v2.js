(()=>{
const P=s=>s.trim().split('\n').map(l=>l.split('|')),v=$('view'),EN=x=>`<span class="en">${x}</span>`;
const page=(t,h)=>{v.innerHTML=`<h2>${t}</h2>${h}`;window.scrollTo(0,0)};
/* back */
let stack=[];const top0=document.querySelector('main header').nextElementSibling;
const bk=btn(top0,'↩ رجوع',()=>{const n=stack.pop();if(n)v.replaceChildren(...n)});
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.id==='home'){stack=[];return}
if(!v.contains(b)||b.matches('.opt,[aria-pressed]')||v.querySelector('.opt'))return;const n=[...v.childNodes];setTimeout(()=>{if(n[0]!==v.firstChild)stack.push(n)},0)},true);
/* cheer */
const CH=['🌟 رائع يا بطل!','🚀 ممتاز، استمر!','👏 إجابة ذكية!','💪 أنت تتقدم!','🌹 أحسنت!'],
WIS=['﴿وَقُل رَّبِّ زِدْنِي عِلْمًا﴾ [طه: 114]','﴿إِنَّ مَعَ الْعُسْرِ يُسْرًا﴾ [الشرح: 6]','قال ﷺ: «من سلك طريقاً يلتمس فيه علماً سهّل الله له به طريقاً إلى الجنة» (رواه مسلم)','سمِّ الله، وخذها خطوة خطوة.','حكمة: الخطأ اليوم درس يحميك يوم الامتحان.','حكمة: قليل دائم خير من كثير منقطع.','اذكر الله: سبحان الله وبحمده 🤍'];
let wi=0;const cheer=document.createElement('section');cheer.hidden=true;v.after(cheer);
document.addEventListener('click',e=>{const b=e.target.closest('.opt');if(!b)return;const good=!b.classList.contains('no');cheer.hidden=false;
cheer.innerHTML=`<b>${good?CH[wi%CH.length]:'🌱 لا بأس، راجع السبب وحاول'}</b><br>${WIS[wi++%WIS.length]}`;
if(good)for(let k=0;k<8;k++){const s=document.createElement('span');s.className='fall';s.textContent=['🌸','🌹','🌼','✨'][k%4];s.style.left=Math.random()*95+'vw';document.body.append(s);setTimeout(()=>s.remove(),1600)}});
document.addEventListener('click',e=>{if(!e.target.closest('.opt'))cheer.hidden=true},true);
/* content */
const X=[null,`I have known him ___ 2020.|since|for|ago
___ you finished yet?|Have|Are|Did`,
`Remember ___ your ID tomorrow.|to bring|bringing|bring
I remember ___ him last year.|meeting|to meet|meet
He stopped ___ because it was bad for his health.|smoking|to smoke|smoke
On the way home, she stopped ___ some bread.|to buy|buying|buy`,
`After she ___ her homework, she watched TV.|had finished|has finished|was finish
Before he left, he ___ all the lights.|had turned off|has turned off|turning off
By the time we arrived, the film ___.|had started|has started|starting
She said that she ___ the man before.|had seen|has see|seeing`,
`It’s 100% certain. The sun ___ rise tomorrow.|will|might not|may
He has studied hard, so he ___ pass.|may well|won’t|may not
It’s almost certain he will not come. He ___ come.|probably won’t|will probably|may well`];
const PR=`This is Sara’s bag. It is ___ bag.|her|she|hers is
The boys lost ___ keys.|their|they|them
___ are very happy today.|They|Their|Them
___ going to the park now.|They’re|Their|There
Is this ___ book?|your|you|you’re
___ my best friend.|You’re|Your|You
I saw Ali and spoke to ___.|him|he|his
The cat hurt ___ leg.|its|it’s|it`;
const VF=P(`go|went|gone|يذهب
come|came|come|يأتي
see|saw|seen|يرى
eat|ate|eaten|يأكل
drink|drank|drunk|يشرب
write|wrote|written|يكتب
speak|spoke|spoken|يتكلم
take|took|taken|يأخذ
give|gave|given|يعطي
know|knew|known|يعرف
get|got|got|يحصل
make|made|made|يصنع
do|did|done|يفعل
have|had|had|يملك
say|said|said|يقول
tell|told|told|يخبر
find|found|found|يجد
think|thought|thought|يفكر
buy|bought|bought|يشتري
bring|brought|brought|يحضر
teach|taught|taught|يعلّم
feel|felt|felt|يشعر
leave|left|left|يغادر
meet|met|met|يقابل
run|ran|run|يركض
become|became|become|يصبح
begin|began|begun|يبدأ
swim|swam|swum|يسبح
drive|drove|driven|يقود
read|read|read|يقرأ
put|put|put|يضع
cut|cut|cut|يقطع
hit|hit|hit|يضرب
let|let|let|يسمح
cost|cost|cost|يكلّف
shut|shut|shut|يغلق
like|liked|liked|يحب
study|studied|studied|يدرس
stop|stopped|stopped|يتوقف
play|played|played|يلعب`);
const PASS=[[['Lina’s new club','Lina felt shy when she started college. She decided to join a photography club. At first, she only listened. After two months, she showed her pictures at a small exhibition, and her confidence grew.',`How did Lina feel at first?|shy|angry|bored
What did she join?|a photography club|a chess club|a sports team
What helped her confidence grow?|showing her pictures|leaving college|staying silent`]],
[['Sami’s plan','Sami had three exams in one week and felt stressed. His sister advised him to make a timetable and put the hardest subject first. He also stopped using his phone while studying. By the end of the week, he felt calmer.',`Why was Sami stressed?|He had three exams|He lost his phone|He had no sister
Who advised him?|his sister|his teacher|his friend
What did he stop doing while studying?|using his phone|drinking water|sleeping`]],
[['The blue notebook','Huda lost her blue notebook on a bus. A week later, she met a new neighbour. While they were talking, the neighbour mentioned that she had found a notebook on a bus. It turned out to be Huda’s.',`Where did Huda lose her notebook?|on a bus|at school|in a park
Who found it?|her new neighbour|her brother|the driver
The story is about …|a coincidence|a football match|a job`]],
[['A village online','A small village was far from the city. When it got a good Internet connection, some women started selling their food online. Now people from other towns order it. The village may get more jobs in the future.',`What changed the village?|an Internet connection|a new airport|a factory
What did the women sell?|food|cars|phones
“may get more jobs” shows …|possibility|certainty|the past`]]];
function quiz(title,l){l=mix(l);let i=0,ok=0;const show=()=>{const[q,a,b,c]=l[i];page(title,`<section>${i+1}/${l.length} | ✔ ${ok}<h2 class="en">${q}</h2><div id="opts"></div></section>`);
mix([a,b,c]).forEach(x=>{const e=btn($('opts'),x,()=>{$('opts').querySelectorAll('button').forEach(o=>{o.disabled=true;if(o.textContent===a)o.classList.add('ok')});if(x===a){ok++;beep([523,659,784,1047])}else{e.classList.add('no');beep([300,200,120])}
btn(v,i<l.length-1?'Next':'Result',()=>{if(++i<l.length)return show();page(title,`<section><h2>🏁 ${ok}/${l.length}</h2></section>`)})},'opt')})};show()}
const DICT={shy:'خجول',exhibition:'معرض',confidence:'ثقة',stressed:'متوتر',timetable:'جدول',advised:'نصح',neighbour:'جار',mentioned:'ذكر',village:'قرية',connection:'اتصال',certainty:'تأكّد',worry:'قلق',survey:'استطلاع',research:'بحث',coincidence:'مصادفة',colleague:'زميل',stranger:'غريب',possibility:'احتمال'};
W.forEach(x=>{if(!x.w.includes(' '))DICT[x.w]=x.ar});
const tap=t=>t.replace(/[A-Za-z][A-Za-z-]*/g,m=>DICT[m.toLowerCase()]?`<u class="w" data-m="${DICT[m.toLowerCase()]}">${m}</u>`:m);
document.addEventListener('click',e=>{const w=e.target.closest('.w');if(w)w.textContent.includes('=')?0:w.textContent+=' = '+w.dataset.m});
function passage(t,x,q){const Q=P(q);page('📖 '+t,`<section><p class="en">${tap(x)}</p>اضغط على الكلمة التي تحتها خط لترى معناها.</section>`);
btn(v,'⭕ أسئلة ضع دائرة',()=>{quiz(t,Q)});
btn(v,'💡 الحل',()=>{page('💡 حل: '+t,`<section><p class="en">${x}</p></section>`+Q.map(([q,a])=>`<section class="en"><b>${q}</b><br>✔ ${a}</section>`).join(''))})}
const readingX=u=>passage(...PASS[u][0]);
const outside=()=>{page('🌍 قطع خارجية','');[...window.UNSEEN,...PASS.map(p=>p[0])].forEach(([t,x,q])=>btn(v,t,()=>passage(t,x,q),'level'))};
const verbs=()=>{page('🔤 تصريفات الأفعال',`<section>V1 مصدر، V2 ماضٍ، V3 تصريف ثالث. الأفعال مثل <bdi>cut, put, read</bdi> لا يتغير شكلها.</section><section class="en" style="overflow-x:auto"><table style="width:100%"><tr><th>V1</th><th>V2</th><th>V3</th><th></th></tr>${VF.map(r=>`<tr>${r.map(c=>`<td>${c}</td>`).join('')}</tr>`).join('')}</table></section>`);
btn(v,'⭕ تدرّب على التصريفات',()=>{quiz('Verb forms',mix(VF.filter(([a,b])=>b!==a+'ed'&&b!==a+'d')).slice(0,15).map(([a,b,c])=>{const k=Math.random()<.5,ans=k?b:c;return[`${k?'V2':'V3'} of “${a}” is ___.`,ans,a+(a.endsWith('e')?'d':'ed'),a+'ing']}))})};
const pron=()=>{page('👥 Pronouns: they, their, you','<section class="en">I · me · my<br>you · you · your<br>he · him · his<br>she · her · her<br>it · it · its<br>we · us · our<br>they · them · their</section><section>الأول فاعل قبل الفعل، والثاني مفعول به، والثالث للملكية وبعده اسم. انتبه: <bdi>their</bdi> ملكهم، <bdi>there</bdi> هناك، <bdi>they’re = they are</bdi>. و <bdi>your</bdi> ملكك، <bdi>you’re = you are</bdi>.</section>');btn(v,'⭕ تدريب',()=>quiz('Pronouns',P(PR)))};
const line=()=>page('📏 خط الاحتمالات',`<section class="en">${[['won’t',0],['probably won’t',15],['might / may not',30],['may / might / could',50],['may / might / could well',70],['will probably',85],['will',100]].map(([w,n])=>`${w} <b>${n}%</b><div style="height:.6rem;border-radius:1rem;background:var(--hi);width:${n||2}%"></div>`).join('')}</section><section>الكتاب يضع <bdi>won’t</bdi> عند 0% و <bdi>may/might/could</bdi> عند 50% و <bdi>will</bdi> عند 100%. باقي النسب تقريبية للترتيب فقط.</section>`);
const EXP=[null,[['remember + to','تذكّر أن تفعل (واجب لم يحدث بعد)','Remember to post the letter.'],['remember + ing','تتذكر شيئاً حدث','I remember hearing that song.'],['stop + ing','توقف عن الفعل نفسه','He stopped working.'],['stop + to','توقف كي يفعل شيئاً آخر','We stopped to ask the way.']],
[['after','بعده الحدث الأول غالباً بـ had + V3','After he had eaten, he slept.'],['before','الحدث الذي قبل before حدث أولاً','She had left before I arrived.'],['when / by the time','الأسبق بالماضي التام','By the time we came, they had gone.'],['that','يربط جملتين، والأسبق بـ had + V3','I realised that I had left the key.'],['while','بعده ماضٍ مستمر','While I was walking, it rained.']],null];
const L=()=>{const t=Date.now();const l=[...[0,1,2,3].flatMap(u=>mix(window.BANK[u]).slice(0,25).map(q=>[...q.slice(0,4),'قواعد الوحدة '+(u+1)])),...mix(W).slice(0,30).map(x=>[x.s,x.w,...mix(W.filter(o=>!near(o,x)&&o.p===x.p)).slice(0,2).map(o=>o.w),'كلمات الوحدة '+(x.u+1)]),...[0,1,2,3].flatMap(u=>P(window.READ[u][1]).slice(0,5).map(q=>[...q,'قطعة الوحدة '+(u+1)]))];
let i=0,score=0;const miss={};const show=()=>{const[q,a,b,c,tag]=l[i];page('🧪 امتحان المستوى (150)',`<section>${i+1}/150<div id="prog"><i style="width:${i/1.5}%"></i></div><h2 class="en">${q}</h2><div id="opts"></div></section>`);
mix([a,b,c]).forEach(x=>btn($('opts'),x,()=>{if(x===a)score++;else miss[tag]=(miss[tag]||0)+1;if(++i<150)return show();page('📊 نتيجتك',`<section><h2>${score}/150 = ${Math.round(score/1.5)} من 100</h2>الزمن ${Math.round((Date.now()-t)/60000)} دقيقة<br><b>ركّز على:</b><br>${Object.entries(miss).sort((a,b)=>b[1]-a[1]).map(([k,n])=>`• ${k}: ${n} أخطاء`).join('<br>')||'لا أخطاء 🏆'}</section>`)}))};show()};
const links=()=>page('📚 دوسيات وأوراق سنوات',[['كتاب الطالب (وزارة التربية)','https://moe.edu.ps/storage/app/class12/Puplis%20Book12%202025%20Tawjihi.pdf'],['دوسية السعدي (الوحدات)','https://minhaj.palcurr.com/2025/11/english-mojiza.html'],['بنك أسئلة الوحدة الأولى','https://gazayoufirst.com/2658/englishgrammar01/'],['أوراق وزارية حسب السنة (موقع غير رسمي)','https://tawjihiai.com/past-papers/ps-english']].map(([n,u])=>`<section><a href="${u}" target="_blank" rel="noopener" style="color:var(--main)">${n}</a></section>`).join(''));
const TP=['قسّم كل وحدة على 4 أيام: قواعد، كلمات، قطعة، تعبير.','اعمل دفتر أخطاء وراجعه كل خميس.','اقرأ القطعة بصوت عالٍ ثم لخّصها بسطرين.','في الامتحان ابدأ بالأسهل، ولا تقف طويلاً عند سؤال.','انقل الإجابة بدقة، وراجع رقم السؤال.','نم 7 ساعات على الأقل ليلة الامتحان، وتوكّل على الله.'];
const prev=home;home=()=>{prev();
[...v.querySelector('.units').children].forEach((b,u)=>{const open=b.onclick;b.onclick=()=>{open();const h=v.firstChild,box=document.createElement('div');h.after(box);
btn(box,'⭕ Questions: أسئلة ضع دائرة',()=>quiz('Unit '+(u+1),[...mix(window.BANK[u]).slice(0,20),...P(X[u+1]||'')].filter(q=>q[1])),'level');
btn(box,'📖 Reading 2: القطعة الثانية',()=>readingX(u),'level');
if(EXP[u])btn(box,'🔍 Grammar: شرح مفصل',()=>page('🔍 شرح مفصل',EXP[u].map(([h,d,e])=>`<section><b><bdi>${h}</bdi></b><br>${d}${EN(e)}</section>`).join('')),'level');
if(u===3)btn(box,'📏 Grammar: خط الاحتمالات',line,'level');
v.querySelectorAll('button.level').forEach(x=>{x.innerHTML=x.innerHTML.replace('📐 Grammar','📐 Grammar: القواعد').replace('📖 Reading<','📖 Reading: القراءة<').replace(/📖 Reading$/,'📖 Reading: القراءة').replace('📚 Vocabulary','📚 Vocabulary: الكلمات')})}});
btn(v,'🧪 امتحان المستوى (150 علامة)',L,'level');btn(v,'🔤 Verbs: تصريفات V1 V2 V3',verbs,'level');btn(v,'👥 Grammar: Pronouns',pron,'level');btn(v,'📚 الدوسيات',links,'level');btn(v,'🌍 Reading: قطع خارجية مع الحل',outside,'level');btn(v,'📝 نصائح إضافية',()=>page('📝 نصائح',TP.map(t=>`<section>${t}</section>`).join('')),'level');
[...v.children].filter(b=>b.textContent==='🌍 قطع خارجية').forEach(b=>b.remove())};
const RQ={};window.READ.forEach(([[h,e],q])=>P(q).forEach(x=>RQ[x[0]]=e));
new MutationObserver(()=>{const h=v.querySelector('h2.en');if(h&&RQ[h.textContent]&&!v.querySelector('details'))h.insertAdjacentHTML('beforebegin','<details><summary>📖 اقرأ القطعة</summary>'+EN(RQ[h.textContent])+'</details>')}).observe(v,{childList:true,subtree:true});
document.head.insertAdjacentHTML('beforeend','<style>.w{cursor:pointer;text-decoration-style:dotted}header::after{content:"🌸 🌹 🌼";display:block}.level{box-shadow:0 .25rem 0 var(--hi)}td,th{border-bottom:1px solid var(--main);padding:.2rem}</style>');
$('home').onclick=home;home();
})();
