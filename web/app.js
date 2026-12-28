"use strict";
const $=s=>document.querySelector(s), view=$("#view");
const words=new Map(DATA.words.map(w=>[w.id,w])), records=new Map(DATA.corpus.map(r=>[r.id,r]));
const sorted=[...words.values()].sort((a,b)=>a.form.localeCompare(b.form));
const safe=s=>String(s).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;");
const rich=s=>safe(s).replace(/\*\*(.*?)\*\*/g,"<strong>$1</strong>").replace(/\*([^*]+)\*/g,"<em>$1</em>").replaceAll("`","");
const wrap=s=>'<div class="panel narrow">'+s+'</div>';
const topic=w=>w.topic||"Founding and core vocabulary";
const example=r=>'<blockquote>'+safe(r.text)+'<br><span class="muted">'+safe(r.english)+'</span></blockquote>';
const familyLinks=ids=>'<div class="links">'+ids.map(id=>'<button data-entry="'+id+'">'+safe(words.get(id).form)+'</button>').join("")+'</div>';
const heading=s=>$("h1").textContent=s;
let state={cards:{},scores:{},lesson:0};
function warn(){ $("#notice").textContent="Browser storage unavailable. Progress lasts for this session." }
try{Object.assign(state,JSON.parse(localStorage.getItem("elarin.v1")||"{}"))}catch{warn()}
function save(){try{localStorage.setItem("elarin.v1",JSON.stringify(state))}catch{warn()}}
let player;
function stop(){
 if(player){player.pause();player.onended=null;player=null}
 view.querySelectorAll(".speaking").forEach(el=>el.classList.remove("speaking"));
}
function listen(id){
 return '<div class="links"><button data-audio="'+id+'">▶ Listen</button><button data-audio="'+id+'" data-slow>▶ Slow</button><button data-stop>Stop</button></div>';
}
async function play(id,slow,button){
 view.querySelector("audio")?.pause();
 stop();
 const current=player=new Audio("audio/"+id+".mp3");
 current.playbackRate=slow?0.75:1;
 try{
   await current.play();
   const pair=button.closest("#pair");
   if(player===current&&pair&&!pair.dataset.answered)
     pair.querySelectorAll("[data-pick]").forEach(b=>b.disabled=false);
 }
 catch{if(current===player)$("#notice").textContent="Audio could not play. Check your local audio files."}
}
view.addEventListener("click",event=>{
 const button=event.target.closest("[data-audio]");
 if(event.target.closest("[data-stop]"))stop();
 if(button)play(button.dataset.audio,button.hasAttribute("data-slow"),button);
});
let lexIndex;
function dictionary(id){
 lexIndex??=makeIndex(sorted,DATA.corpus);
 heading("Dictionary");
 view.innerHTML='<p><a href="#start">New to Elarin? Start with one word →</a></p><div class="tools"><input type="search" aria-label="Search" placeholder="Search Elarin or English…"><select aria-label="Topic" id="topic"><option value="">All topics</option>'+
 [...new Set(sorted.map(topic))].sort().map(t=>'<option>'+safe(t)+'</option>').join("")+
 '</select><select id="group" aria-label="Family"><option value="">All entries</option><option value="compound">Compounds</option><option value="core">Core</option><option value="unresolved">Unresolved</option></select><select id="approval" aria-label="Review status"><option value="">All statuses</option><option value="accepted">Approved</option><option value="proposed">Proposed</option><option value="unresolved">Unresolved</option></select><select id="evidence" aria-label="Usage"><option value="">All uses</option><option value="direct">In examples</option><option value="family">In compounds</option><option value="shared">Shared senses</option><option value="gap">Needs context</option></select></div><p id="count" class="muted" aria-live="polite"></p><div class="grid"><div class="list"></div><article class="panel"></article></div>';
 if(!sorted.some(w=>w.family==="unresolved"))$("#group option[value=unresolved]").remove();
 const search=$("input"), list=$(".list"), detail=$("article");
 function show(w){
   stop();
   list.querySelector(".selected")?.classList.remove("selected");
   if(!w){detail.textContent="No match. Try another word or clear your filters.";return}
   list.querySelector('[data-id="'+w.id+'"]')?.classList.add("selected");
   const rationale=DATA.domains.flatMap(d=>d.entries).find(e=>e.word===w.id);
   const shared=lexIndex.synonyms(w), alternatives=lexIndex.splits(w);
   const note=DATA.notes.find(n=>n.ids.includes(w.id));
   const related=lexIndex.parts.get(w.id)||[];
   const examples=lexIndex.usage.get(w.id)||[];
   detail.innerHTML='<div class="row"><small>'+w.id+' · '+w.status+'</small><button id="deck"></button></div><h2>'+safe(w.form)+'</h2><div class="pron">'+w.ipa+'</div>'+listen(w.id)+
   '<div class="art" aria-label="Orbit writing">'+toNative(w.form)+'</div><h3>'+rich(w.senses.join(" · "))+'</h3><p class="muted">'+safe(topic(w))+' · '+w.family+'</p>'+
   (rationale?'<hr><small>Translation need</small><p>'+safe(rationale.need)+'</p>':"")+
   (note?'<hr><small>Compare meanings</small><p>'+safe(note.note)+'</p>'+familyLinks(note.ids.filter(id=>id!==w.id)):"")+
   (w.parts?.length?'<small>Built from</small>'+familyLinks(w.parts):"")+
   (alternatives.length?'<details><summary>Other possible spelling splits</summary><p>These pieces also fit the spelling. Only the listed family above explains the entry.</p>'+alternatives.map(pair=>familyLinks(pair)).join("")+'</details>':"")+
   (shared.length?'<small>Shared English sense</small>'+familyLinks(shared):"")+
   (w.family==="core"&&!examples.length&&!related.length?'<p class="muted">No linked usage yet. This word needs an example.</p>':"")+
   (related.length?'<small>Word family</small>'+familyLinks(related.slice(0,12))+(related.length>12?'<details><summary>Show '+(related.length-12)+' more</summary>'+familyLinks(related.slice(12))+'</details>':""):"")+
   (examples.length?'<hr><small>In use</small>'+examples.slice(0,4).map(example).join(""):"");
   const deck=$("#deck");
   function refresh(){deck.textContent=state.cards[w.id]?"Remove from review":"+ Add to review"}
   refresh();
   deck.onclick=()=>{if(state.cards[w.id])delete state.cards[w.id];else state.cards[w.id]={due:0,level:0};save();refresh()};
 }
 function filter(preferred){
   const matches=lexIndex.search(search.value,$("#topic").value,$("#group").value,$("#approval").value,$("#evidence").value);
   $("#count").textContent=matches.length+(matches.length===1?" entry":" entries");
   const size=60;
   let page=Math.max(0,Math.floor(matches.findIndex(w=>w.id===preferred)/size));
   function display(id){
     const rows=matches.slice(page*size,(page+1)*size);
     const paging=matches.length>size?'<div class="pager"><button data-page="-1" '+(page?"":"disabled")+'>Back</button><span>'+(page+1)+' / '+Math.ceil(matches.length/size)+'</span><button data-page="1" '+((page+1)*size<matches.length?"":"disabled")+'>Next</button></div>':"";
     list.innerHTML=paging+rows.map(w=>'<button data-id="'+w.id+'"><b class="word">'+safe(w.form)+'</b><span>'+rich(w.senses[0])+'</span></button>').join("");
     list.scrollTop=0;
     show(rows.find(w=>w.id===id)||rows[0]);
     if(id&&$(".selected"))list.scrollTop=$(".selected").offsetTop-list.offsetTop-56;
     list.querySelectorAll("[data-page]").forEach(b=>b.onclick=()=>{page+=Number(b.dataset.page);display()});
   }
   display(preferred);
 }
 list.onclick=e=>{const btn=e.target.closest("[data-id]");if(btn)show(words.get(btn.dataset.id))};
 search.oninput=$("#topic").onchange=$("#group").onchange=$("#approval").onchange=$("#evidence").onchange=()=>filter();
 filter(id||"L019");
}
function grammar(){
 heading("Grammar");
 view.innerHTML=wrap('<p>Open a rule to compare examples.</p>'+DATA.rules.map(r=>'<details><summary>'+r.id+' · '+rich(r.text.split(". ")[0])+'</summary><small>'+r.status+'</small><p>'+rich(r.text)+'</p>'+r.examples.map(id=>records.has(id)?example(records.get(id)):familyLinks([id])).join("")+'</details>').join(""));
}
function lessons(){
 heading("Lessons");
 const n=state.lesson,l=DATA.lessons[n];
 const score=()=>Object.values(state.scores).filter(Boolean).length;
 view.innerHTML='<div class="links"><a href="#start">Start here · Six easy listening steps</a><a href="#trial">After lesson 8 · Learning trial</a></div><div class="grid" style="margin-top:22px"><div class="list">'+DATA.lessons.map((item,i)=>'<button data-lesson="'+i+'" class="'+(n===i?"selected":"")+'">'+(i+1)+'. '+safe(item.title)+'</button>').join("")+'</div><article class="panel"><small id="score"></small><h2>'+safe(l.title)+'</h2><p>'+rich(l.goal)+'</p>'+
 l.exercises.map(([q,a],i)=>'<hr><label>'+rich(q)+'<textarea placeholder="Your translation"></textarea></label><details><summary>Compare answer</summary><p>'+rich(a)+'</p><button data-rate="1" data-i="'+i+'">Got it</button> <button data-rate="0" data-i="'+i+'">Try again</button></details><p class="muted" id="result'+i+'"></p>').join("")+
 '<hr><small>Speak</small><p>'+safe(l.speak)+'</p><button id="next" class="primary">'+(n===7?"Return to lesson 1":"Next lesson")+'</button></article></div>';
 function update(){
   $("#score").textContent=score()+" / 16 mastered · Self assessment";
   for(let i=0;i<2;i++)$("#result"+i).textContent=["Keep practicing","Mastered"][state.scores[2*n+i]]||"";
 }
 update();
 const go=i=>{state.lesson=i;save();lessons();window.scrollTo(0,0)};
 document.querySelectorAll("[data-lesson]").forEach(b=>b.onclick=()=>go(+b.dataset.lesson));
 document.querySelectorAll("[data-rate]").forEach(b=>b.onclick=()=>{state.scores[2*n+Number(b.dataset.i)]=Number(b.dataset.rate);save();update()});
 $("#next").onclick=()=>{go((n+1)%8);window.scrollTo(0,0)};
}
function review(){
 heading("Review");
 const ids=Object.keys(state.cards).filter(id=>words.has(id)).sort((a,b)=>state.cards[a].due-state.cards[b].due);
 const due=ids.filter(id=>state.cards[id].due<=Date.now());
 const id=due[0],w=words.get(id);
 view.innerHTML=wrap('<small>'+due.length+' due · '+ids.length+' saved</small>'+
 (w?'<h2>'+safe(w.form)+'</h2><p>What does this word mean?</p><button id="reveal">Show answer</button><div hidden id="answer"><h3>'+rich(w.senses.join(" · "))+'</h3><p>'+w.ipa+'</p>'+listen(id)+'<button id="again">Again in 1 min</button> <button class="primary" id="know">I knew it</button></div>':
 '<h2>'+(ids.length?"Caught up":"Start a review deck")+'</h2><p>'+(ids.length?'Next card due '+new Date(state.cards[ids[0]].due).toLocaleString():'Add a word from the dictionary or try a short starter set.')+'</p><a href="#dictionary">Browse dictionary</a> <button id="refresh">Check now</button>')+
 '<hr><p class="muted">Successful recalls return after 1, 3, 7, 14 and 30 days.</p><button id="starter">Add five starter words</button>'+familyLinks(ids));
 $("#starter").onclick=()=>{for(const x of ["L001","L002","L005","L023","L025"])state.cards[x]??={level:0,due:0};save();review()};
 if(!w){$("#refresh").onclick=review;return}
 $("#reveal").onclick=()=>{$("#answer").hidden=false;$("#reveal").hidden=true};
 function schedule(pass){
   const card=state.cards[id];
   card.due=Date.now()+(pass?[1,3,7,14,30][card.level]*86400000:60000);
   card.level=pass?Math.min(card.level+1,4):0;save();review();
 }
 $("#again").onclick=()=>schedule(false);$("#know").onclick=()=>schedule(true);
}
function scriptPage(){
 heading("Orbit script");
 view.innerHTML=wrap('<p>Type in Latin or paste Orbit text to convert back. Use Shift once per capital.</p><div class="keyboard"></div><hr><a href="../script/practice.pdf">Practice sheets</a> · <a href="../script/fonts/ElarinOrbit.ttf" download>Get the font</a>');
 keyboard($(".keyboard"));
}
function render(){
 view.querySelector("audio")?.pause();
 stop();
 const name=location.hash.slice(1)||"dictionary";
 const pages={dictionary,grammar,lessons,quiz,review,listening,tutor,reader,public:publicLife,workshop,start:firstSteps,trial:trialPage,script:scriptPage};
 const route=Object.hasOwn(pages,name)?name:"dictionary";
 document.querySelectorAll("nav a").forEach(a=>a.hash==="#"+route?a.setAttribute("aria-current","page"):a.removeAttribute("aria-current"));
 pages[route](words.has(name)?name:null);
}
view.addEventListener("click",e=>{const link=e.target.closest("[data-entry]");if(link){if(location.hash==="#"+link.dataset.entry)render();else location.hash=link.dataset.entry}});
window.onhashchange=render;
render();

function quiz(){
 heading("Word quiz");
 const pool=sorted.filter(w=>w.family!=="unresolved");
 const random=()=>pool[Math.floor(Math.random()*pool.length)];
 const seen=new Set();
 let correct=0;
 function step(){
   let w=random();
   while(seen.has(w.id))w=random();
   seen.add(w.id);
   const options=[w];
   while(options.length<4){
     const x=random();
     if(!options.some(y=>y.senses.some(s=>x.senses.includes(s))))options.push(x);
   }
   for(let i=3;i>0;i--){
     const j=Math.floor(Math.random()*(i+1));
     [options[j],options[i]]=[options[i],options[j]];
   }
   view.innerHTML=wrap('<small>Word '+seen.size+' / 5</small><h2>'+safe(w.form)+'</h2>'+listen(w.id)+
     '<p>Choose the closest meaning.</p><div class="links">'+options.map(x=>'<button data-guess="'+x.id+'">'+rich(x.senses[0])+'</button>').join("")+'</div><p id="feedback" role="status"></p><button id="advance" hidden class="primary">Continue</button>');
   const buttons=view.querySelectorAll("[data-guess]");
   for(const btn of buttons)btn.onclick=()=>{
     for(const b of buttons)b.disabled=true;
     const right=btn.dataset.guess===w.id;
     if(right)correct++;
     else state.cards[w.id]={level:0,due:0};
     save();
     $("#feedback").textContent=(right?"Correct. ":"Added to review. ")+w.form+" — "+w.senses.join(", ");
     $("#advance").hidden=false;
   };
   $("#advance").onclick=()=>{
     if(seen.size<5)return step();
     state.best=Math.max(state.best||0,correct);save();
     view.innerHTML=wrap('<h2>'+correct+' / 5 correct</h2><p>Best score '+state.best+' / 5</p><button id="againQuiz">Try another set</button> <a href="#review">Review missed words</a>');
     $("#againQuiz").onclick=quiz;
   };
 }
 step();
}

function listening(){
 heading("Listening room");
 const story=DATA.listening.story;
 view.innerHTML=wrap('<small>Conversation · Tea for two</small><h2>Listen for the order</h2>'+
   '<p>What happened yesterday? What is the speaker making today?</p>'+listen("tea")+
   '<details><summary>Read along</summary>'+story.map(example).join("")+
   '<p>In fast speech <em>mi ra</em> (I + past) can sound like <em>mira</em> (child). Listen for two separate beats.</p>'+
   '<button data-audio="separated">▶ Word by word</button> <button data-stop>Stop</button></details>'+
   '<h3>Which word did you hear?</h3><div id="pair"></div><hr><h3>Practice both roles</h3>'+
   DATA.dialogues.map(d=>'<details><summary>'+safe(d.title)+'</summary>'+d.turns.map(turn=>{
     const [speaker,id]=turn.split(" "),r=records.get(id);
     return '<p><b>'+speaker+'</b> · '+safe(r.text)+'<br>'+safe(r.english)+'</p>'+listen(id)
   }).join("")+'</details>').join("")+
   '<p class="muted">The opening recording uses a generated conversational voice. Isolated words and role practice use a phonetic synthesizer. Follow the IPA for stress and vowel boundaries.</p>');
 const pairs=DATA.listening.pairs;
 let index=0,score=0;
 function trial(){
   stop();
   if(index===pairs.length){
     $("#pair").innerHTML='<p>'+score+' / '+index+' correct</p><button id="restart">Practice again</button>';
     $("#restart").onclick=()=>{
       index=score=0;trial();$("#pair").scrollIntoView({block:"center"});
     };
     return;
   }
   const pair=pairs[index],id=pair[Math.floor(Math.random()*2)];
   $("#pair").innerHTML='<small>Contrast '+(index+1)+' / '+pairs.length+'</small>'+listen(id)+
    '<div class="links">'+pair.map(k=>'<button data-pick="'+k+'">'+safe(words.get(k).form)+'</button>').join("")+'</div>'+
    '<p role="status" id="verdict"></p><button hidden id="another">Continue</button>';
   delete $("#pair").dataset.answered;
   const choices=view.querySelectorAll("[data-pick]");
   choices.forEach(b=>b.disabled=true);
   for(const choice of choices)choice.onclick=()=>{
     $("#pair").dataset.answered="yes";
     for(const el of choices)el.disabled=true;
     const right=id===choice.dataset.pick;
     if(right)score++;
     const target=words.get(id);
     $("#verdict").textContent=(right?"Correct. ":"Listen again. ")+target.form+" "+target.ipa+" — "+target.senses[0];
     $("#another").hidden=false;
   };
   $("#another").onclick=()=>{index++;trial()};
 }
 trial();
}

function reader(){
 heading("The reading room");
 view.innerHTML='<div class="grid library"><div class="list">'+DATA.anthology.map((piece,i)=>
   '<button data-piece="'+i+'"><b class="word">'+safe(piece.title)+'</b><span>'+piece.genre+'</span></button>').join("")+
   '</div><article class="panel"></article></div>';
 const article=view.querySelector("article");
 function openPiece(i){
   article.querySelector("audio")?.pause();
   stop();
   const piece=DATA.anthology[i];
   view.querySelectorAll("[data-piece]").forEach(b=>b.setAttribute("aria-pressed",b.dataset.piece===String(i)));
   article.innerHTML='<small>'+piece.genre+' · '+piece.id+'</small><h2>'+safe(piece.title)+'</h2>'+
     (piece.music?'<p class="muted">Instrumental accompaniment</p><audio controls preload="none" src="music/'+piece.music+'.mp3"></audio>':"")+
     '<div class="links"><button id="meaning" aria-pressed="false">English</button><button id="native" aria-pressed="false">Orbit</button></div>'+
     '<p class="muted">Select a word for its reading and meaning.</p><div id="lookup"></div>'+
     piece.lines.map(id=>{
       const r=records.get(id);
       const label=piece.speakers?.[id];
       return '<div class="line">'+(label?'<small>'+label+' · </small>':'')+r.text.split(/\s+/).map((token,j)=>
         '<button data-word="'+r.words[j]+'">'+safe(token)+'</button>').join(" ")+
         '<div class="orbit" hidden>'+toNative(r.text)+'</div><div class="translation" hidden>'+safe(r.english)+'</div></div>';
     }).join("")+'<div class="translation" hidden><hr><h3>'+safe(piece.english)+'</h3>'+safe(piece.note)+'</div>';
   for(const [button,selector] of [["#meaning",".translation"],["#native",".orbit"]]){
     const toggle=article.querySelector(button);
     toggle.onclick=()=>{
       const active=toggle.getAttribute("aria-pressed")==="true";
       toggle.setAttribute("aria-pressed",!active);
       article.querySelectorAll(selector).forEach(n=>n.hidden=active);
     };
   }
   article.querySelectorAll("[data-word]").forEach(b=>b.onclick=()=>{
     const w=words.get(b.dataset.word);
     article.querySelector("audio")?.pause();
     const box=$("#lookup");
     box.innerHTML='<b>'+safe(w.form)+'</b> '+w.ipa+' · '+safe(w.senses.join(", "))+' · '+w.status+listen(w.id);
     b.closest(".line").after(box);
   });
   article.querySelector("audio")?.addEventListener("play",stop);
 }
 view.querySelectorAll("[data-piece]").forEach(b=>b.onclick=()=>openPiece(+b.dataset.piece));
 openPiece(0);
}
