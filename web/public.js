"use strict";
function publicLife(){
 heading("Public life");
 const scenes=DATA.publicLife;
 state.field??={};
 let index=Math.max(0,scenes.findIndex(s=>!state.field[s.id]));
 view.innerHTML='<div class="grid library"><div><p class="muted" id="fieldProgress"></p><div class="list" id="fieldMenu"></div></div><article class="panel" id="fieldCard"></article></div>';
 const menu=$("#fieldMenu"),card=$("#fieldCard");
 function progress(){
   const completed=scenes.filter(s=>state.field[s.id]).length;
   $("#fieldProgress").textContent=completed+" of "+scenes.length+" understood";
   menu.innerHTML=scenes.map((s,i)=>'<button data-task="'+i+'" aria-pressed="'+(i===index)+'"><b>'+safe(s.title)+'</b><span>'+safe(s.topic)+(state.field[s.id]?" ✓":"")+'</span></button>').join("");
   menu.querySelectorAll("button").forEach(b=>b.onclick=()=>{index=Number(b.dataset.task);draw();focusCard()});
   const active=menu.querySelector("[aria-pressed=true]");
   const offset=active.getBoundingClientRect().top-menu.getBoundingClientRect().top;
   if(offset<0||offset+active.offsetHeight>menu.clientHeight)menu.scrollTop+=offset;
 }
 function focusCard(){
   card.scrollIntoView({block:"start"});card.querySelector("h2").focus({preventScroll:true});
 }
 function draw(){
   stop();progress();
   const s=scenes[index];
   const interview=s.kind==="Interview";
   card.innerHTML='<small>'+s.id+' · '+s.kind+'</small><h2 tabindex="-1">'+safe(s.title)+'</h2>'+
     '<p class="muted">Practice scenario · '+(interview?"Read both roles, then answer as yourself.":"Find the details that change what you should do.")+'</p>'+
     '<button id="transcript" aria-pressed="false">Hide text for listening</button>'+
     s.lines.map((id,i)=>{
       const r=records.get(id);
       return '<div class="fieldLine"><small>'+(interview?"AB"[i%2]:"Line "+(i+1))+'</small><span class="fieldText"> '+safe(r.text)+'</span>'+listen(id)+'</div>';
     }).join("")+'<hr><h3>'+safe(s.question)+'</h3><div class="links" id="options">'+
     s.options.map((x,i)=>'<button data-choice="'+i+'">'+safe(x)+'</button>').join("")+'</div>'+
     '<div id="fieldFeedback" role="status"></div><button id="nextField" hidden class="primary">Continue</button>';
   const toggle=$("#transcript");
   toggle.onclick=()=>{
     const hide=toggle.getAttribute("aria-pressed")==="false";
     toggle.setAttribute("aria-pressed",hide);
     toggle.textContent=hide?"Show Elarin":"Hide text for listening";
     card.querySelectorAll(".fieldText").forEach(span=>span.hidden=hide);
   };
   const answers=card.querySelectorAll("[data-choice]");
   answers.forEach(b=>b.onclick=()=>{
     const right=Number(b.dataset.choice)===s.correct;
     const feedback=$("#fieldFeedback");
     if(!right){
       feedback.textContent="Try again. "+s.clue;
       return;
     }
     state.field[s.id]=true;save();progress();
     answers.forEach(option=>option.disabled=true);b.classList.add("selected");
     feedback.innerHTML='<p>Correct. '+safe(s.clue)+'</p><details><summary>Check the translation</summary>'+
       s.lines.map(id=>example(records.get(id))).join("")+'</details>';
     const extra=records.get(s.extend);
     feedback.insertAdjacentHTML("beforeend",'<p><b>Your turn</b> · '+safe(s.cue)+'</p><details class="model"><summary>Hear one possible reply</summary>'+example(extra)+listen(extra.id)+
       '<small>Word list</small>'+familyLinks([...new Set(extra.words)])+'</details>');
     const next=$("#nextField");
     next.hidden=false;
     next.textContent=scenes.every(x=>state.field[x.id])?"Review another passage":"Next unfinished passage";
   });
   $("#nextField").onclick=()=>{
     let offset=1;
     while(offset<=scenes.length&&state.field[scenes[(index+offset)%scenes.length].id])offset++;
     index=(index+(offset>scenes.length?1:offset))%scenes.length;draw();focusCard();
   };
 }
 draw();
}
