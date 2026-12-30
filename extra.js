(()=>{
const P=s=>s.trim().split('\n').map(l=>l.split('|'));
const T=['A New Start','Under Pressure','A Funny Thing Happened','The Shrinking World'];
const R=[
[['Comfort zone & college life','Mahmoud is in his first week at college abroad. English there sounds different, but he is getting used to it, and he has joined the Palestine Society and two other clubs. Another text explains that your comfort zone is where you feel safe. Staying there helps when you are stressed, but trying new things helps you develop. Fear and excuses keep people stuck.','محمود في أسبوعه الأول بالجامعة خارج بلده. يجد الإنجليزية صعبة لكنه يعتاد عليها، وانضم إلى جمعية فلسطين وناديين آخرين. والنص الثاني: منطقة الراحة هي ما يشعرك بالأمان، وهي مفيدة وقت التوتر، لكن تجربة الجديد تطورك، والخوف والأعذار تبقي الناس عالقين.'],
`Where did Mahmoud find a connection with home?|The Palestine Society|The Chess Club|The library
What was difficult for him at first?|The language|The food|The weather
Staying in your comfort zone is useful when you are …|under stress|learning something new|reaching your potential
What helps people feel positive about themselves?|Making progress|Avoiding change|Making excuses
Why do some people not try new things?|They are afraid of failing|They have too many clubs|They are too confident`],
[['Time management & young people’s worries','Tips: divide big tasks and reward yourself, stop making excuses and start now, make a list with priorities, persevere or take a short break, and look after your health. A poll of over 12,000 young Australians (14–18) found that finding a job was the biggest worry, and the environment was only seventh.','نصائح لإدارة الوقت: قسّم المهمة وكافئ نفسك، ابدأ الآن دون أعذار، رتّب أولوياتك، ثابر أو خذ استراحة قصيرة، واهتم بصحتك. واستطلاع لأكثر من 12 ألف شاب أسترالي أظهر أن إيجاد عمل أكبر همّ، والبيئة في المرتبة السابعة.'],
`What was the biggest worry in the poll?|Finding a job|The environment|Health
The environment came …|seventh|first|third
What should you do with large tasks?|Divide them into smaller parts|Leave them till the end|Do them without breaks
If persevering doesn’t work, you should …|have a short break|give up|sleep less
How old were the people in the poll?|14 to 18|18 to 25|10 to 12`],
[['Coincidences & funny stories','A coincidence is an unexpected connection, like meeting someone you know far from home. Maths shows it is not so strange: with 23 people there is a 50% chance that two share a birthday. In one story, a writer patted a bald man, thinking he was a colleague, but he was a stranger.','المصادفة رابط غير متوقع، مثل لقاء شخص تعرفه بعيداً عن بلدك. والرياضيات تبين أنها ليست غريبة جداً: بين 23 شخصاً احتمال 50% أن يشترك اثنان بيوم الميلاد. وفي قصة، ربّت الكاتب على رأس رجل أصلع ظنه زميله فإذا هو غريب.'],
`How many people give a 50% chance of a shared birthday?|23|48|50
With 48 people the chance is about …|95%|50%|10%
The man the writer patted was …|a stranger|Dan|his boss
Why are some people reluctant to accept the scientific explanation?|It is less exciting|It is too short|It is about birthdays
Coincidences are not surprising because …|our lives have so many events|they never happen|we meet few people`],
[['Communication today','A parent worries that teenagers spend too long online. Research says many fears are not justified, because young people can tell the online world from the real one. Technology helps economies, especially in remote areas, and can help young Palestinians start companies that cross borders.','أحد الوالدين قلق من طول وقت المراهقين على الإنترنت. والأبحاث ترى أن كثيراً من المخاوف غير مبررة لأن الشباب يميزون العالم الافتراضي عن الحقيقي. والتكنولوجيا تنمي الاقتصاد خاصة في المناطق النائية، وتساعد الشباب الفلسطيني على تأسيس شركات تتخطى الحدود.'],
`Who is worried at the start?|A parent|A teenager|A company
According to Dr Amy Lehane, young people …|know the online world from the real one|cannot use language properly|never text
The main form of communication for young people is …|texting|letters|television
Technology is especially useful for …|remote areas|only rich cities|older people only
What does technology break, according to the article?|borders|phones|schools`]];
window.READ=R;const PH=P(`get used to|يعتاد على|You will soon ___ your new school.
participate in|يشارك في|Many students ___ the debate.
give up|يستسلم|Never ___ trying.
feel like|يرغب في|I don’t ___ cooking today.
catch up with|يلتقي ويتبادل الأخبار|It was great to ___ my old friends.
run into|يقابل صدفة|You may ___ a friend at the market.
come across|يجد صدفة|Did you ___ any old photos?
put up|يستضيف|We can ___ you for the night.
turn out|يتبيّن|It may ___ to be true.
keep in touch|يبقى على اتصال|Let’s ___ after school ends.
on purpose|عن قصد|He broke it ___.
on time|في الموعد|Please be ___.
on business|في رحلة عمل|My father is in Amman ___.
on duty|أثناء العمل|The police officer is ___ tonight.`);
const CM=`co + founder means …|a person who starts something with others|a person who starts it alone|a person who closes it
mis + understand means …|understand wrongly|understand together|understand again
Please don’t ___ in class.|misbehave|co-behave|behaveco
She flew with her ___.|co-pilot|mis-pilot|pilot-co
I think I ___ you. Did you say Austria?|misheard|co-heard|heardmis
Both authors wrote it; they are ___.|co-writers|mis-writers|writers-mis
Adverts can ___ people and give wrong ideas.|mislead|co-lead|leadmis
Students often ___ words that look alike.|misuse|co-use|usemis
My ___ and I share an office.|co-worker|mis-worker|workerco
Solving it together needs ___.|co-operation|mis-operation|operation-mis`;
const APP=['I am applying for this course because I have been interested in the environment for many years, and I would like to work in this field. I have been reading books about environmental science since I was thirteen years old, so I know the basic ideas, but I need to extend what I know. At the moment, I am studying biology, geography and English, and these subjects will be useful. I have been a member of the school Environment Society since I started secondary school. After my final exams, I plan to do this course and then apply to university. I hope my application is successful, and I am looking forward to studying at your college.',
'I am applying for a course in computer science because I am sure this is where my future is. I have been interested in computers since I was a child. At school, I am studying maths, physics and English. I have also learnt some programming at home, and I have made a simple website for my school. I am a member of the science club, where I have learnt to work in a team and manage my time. I enjoy solving problems and I do not give up easily. In the future, I would like to start my own company in Palestine. I am looking forward to the challenges of studying at this level.'];
const STORY=['A strange coincidence. Last summer, I was travelling to Ramallah by bus. While I was reading, an old man sat next to me. We started talking, and he mentioned that he had worked in a small school in Jenin. I was surprised because my father had studied there. When I showed him a photo of my father, he recognised him immediately. He had been his English teacher! That evening, I gave my father the old man’s number. They have kept in touch since then. It really is a small world.',
'A funny misunderstanding. One day, I was waiting for my friend outside a shop. I saw a boy who was wearing the same jacket, and he was standing with his back to me. I ran to him, patted him on the shoulder and shouted, “You are late again!” When he turned around, I realised that he was a complete stranger. I had made an embarrassing error. I said sorry, and we both laughed. A minute later, my real friend arrived and asked me why my face was red.'];
const W=[APP,APP,STORY];
function quiz(title,list,again,limit){const v=$('view');let i=0,ok=0;const l=mix(list).slice(0,limit||list.length),start=Date.now();
function show(){const[q,a,b,c]=l[i];v.innerHTML=`<section><div id="prog"><i style="width:${i/l.length*100}%"></i></div><div>${title} | ${i+1}/${l.length} | ✔ ${ok}</div><h2 class="en">${q}</h2><div id="opts"></div></section>`;
mix([a,b,c]).forEach(x=>{const e=btn($('opts'),x,()=>{$('opts').querySelectorAll('button').forEach(o=>{o.disabled=true;if(o.textContent===a)o.classList.add('ok')});if(x===a){ok++;beep([523,784])}else{e.classList.add('no');beep([220,160])}
btn(v,i<l.length-1?'Next':'Result',()=>{if(++i<l.length)return show();const pc=Math.round(ok/l.length*100);v.innerHTML=`<section><h2>${pc>=90?'🏆':pc>=60?'⭐':'💪'} ${ok}/${l.length} (${pc}%)</h2>الوقت: ${Math.round((Date.now()-start)/1000)} ثانية</section>`;if(pc>=90)party();btn(v,'Play again',again)})},'opt')})}
show()}
const gram=u=>window.BANK[u].map(x=>x.slice(0,4));
const ph=()=>PH.map(([w,ar,s])=>[s+' ('+ar+')',w,...mix(PH.filter(x=>x[0]!==w)).slice(0,2).map(x=>x[0])]);
function reading(u,back){const v=$('view'),[[h,e,a]]=R[u];v.innerHTML=`<section><h2 class="en">${h}</h2><p class="en">${e}</p><details><summary>الشرح بالعربي</summary>${a}</details></section>`;btn(v,'أسئلة ضع دائرة على القطعة',()=>quiz('Reading',P(R[u][1]),back))}
function writing(u){const v=$('view');if(u===3)return survey();
const key='draft'+u;let t0=0;
v.innerHTML=`<h2 class="en">${u<2?'Application / Personal statement':'Story: coincidence or misunderstanding'}</h2><section>${u<2?'1) سبب التقديم 2) دراستك ونشاطاتك 3) لماذا تناسبك الدورة 4) خاتمة. المطلوب في الكتاب لطلب الالتحاق نحو 200 كلمة.':'1) متى وأين 2) ماذا كان يحدث (past continuous) 3) ماذا حدث (past simple) 4) ما حدث قبل ذلك (past perfect) 5) النهاية.'}${W[u].map((m,k)=>`<details><summary>Model ${k+1}</summary><p class="en">${m}</p></details>`).join('')}</section><textarea id="tx" dir="ltr" rows="9" style="box-sizing:border-box;width:100%;font:inherit;background:var(--card);color:var(--ink);border-radius:1rem;padding:.6rem" placeholder="Write here…"></textarea><p id="inf">⏱️ 0:00 | 0 words</p>`;
const tx=$('tx');try{tx.value=localStorage.getItem(key)||''}catch(e){}
const info=()=>{const s=t0?Math.floor((Date.now()-t0)/1000):0;$('inf').textContent=`⏱️ ${Math.floor(s/60)}:${String(s%60).padStart(2,'0')} | ${tx.value.trim().split(/\s+/).filter(Boolean).length} words`};
tx.oninput=()=>{t0=t0||Date.now();try{localStorage.setItem(key,tx.value)}catch(e){}info()};info();
const id=setInterval(()=>{if(!tx.isConnected)return clearInterval(id);info()},1000);
btn(v,'✅ أنهيت: افحص كتابتي',()=>{clearInterval(id);info();if($('chk'))return;const s=tx.value.trim();v.insertAdjacentHTML('beforeend',`<section id="chk">${[['تبدأ بحرف كبير',/^[A-Z]/.test(s)],['تنتهي بعلامة ترقيم',/[.!?”]$/.test(s)],['80 كلمة على الأقل',s.split(/\s+/).length>=80],['لا يوجد i صغيرة وحدها',!/\bi\b/.test(s)]].map(([n,g])=>(g?'✔ ':'✘ ')+n).join('<br>')}<p>هذا فحص شكلي فقط، اعرض كتابتك على معلمك لتصحيح اللغة.</p></section>`)})}
function survey(){const v=$('view'),F=[['How old are you?',['14–16','17–18','19+']],['Do you own a smartphone?',['Yes','No']],['How often do you use social media?',['Never','Once a day','Many times a day']],['Which do you use for studying?',['Books','Internet','TV']],['What is your opinion of social media?',null]];
v.innerHTML=`<section class="en"><h2>Questionnaire: Social media</h2>${F.map(([q,o],n)=>`<p><b>${n+1}. ${q}</b><br>${o?o.map(x=>`<label><input type="${n===3?'checkbox':'radio'}" name="q${n}"> ${x}</label> `).join(''):'<input id="op" style="width:100%">'}</p>`).join('')}</section><section>عند تصميم استبيان: أسئلة قصيرة وواضحة، من العام إلى الخاص، ويستطيع الجميع إجابتها، وجرّبه قبل توزيعه.</section>`;
btn(v,'Submit',()=>{const done=F.filter(([q,o],n)=>o?v.querySelector(`[name=q${n}]:checked`):$('op').value.trim()).length;if(!$('res'))v.insertAdjacentHTML('beforeend','<h2 id="res"></h2>');$('res').textContent=done===F.length?'🎉 أكملت الاستبيان':`أجبت ${done} من ${F.length}، أكمل الباقي`})}
let olds=[];
function hub(u){head();const v=$('view'),back=()=>hub(u);v.innerHTML=`<h2 class="en">Unit ${u+1}: ${T[u]}</h2>`;
[['📐 Grammar',olds[u]],['📖 Reading',()=>reading(u,back)],['📚 Vocabulary',()=>words([u])],['🔗 Phrasal verbs & expressions',()=>quiz('Expressions',ph(),back,10)],u===2&&['🧩 co- / mis-',()=>quiz('co- / mis-',P(CM),back)],['✍️ Writing',()=>writing(u)],['🎓 Unit exam',()=>{const f=()=>quiz('Exam',[...mix(gram(u)).slice(0,10),...P(R[u][1]),...mix(ph()).slice(0,5)],f);f()}]].filter(Boolean).forEach(([t,f])=>btn(v,t,f,'level'))}
const prev=home;home=()=>{prev();const g=$('view').querySelector('.units');olds=[...g.children].map(b=>b.onclick);[...g.children].forEach((b,u)=>{b.onclick=()=>hub(u);b.querySelector('small').innerHTML=`<bdi>${T[u]}</bdi>`})};
$('home').onclick=home;home();
})();
