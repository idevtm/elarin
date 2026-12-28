"use strict";

function readWords(button){
 stop();
 const row=records.get(button.dataset.words);
 const labels=button.closest("section").querySelectorAll("[data-term]");
 const clip=player=new Audio();
 let at=0;
 function next(){
   if(player!==clip)return;
   if(at===row.words.length){stop();return}
   labels[at].classList.add("speaking");
   clip.src="audio/"+row.words[at]+".mp3";
   clip.playbackRate=.85;
   clip.play().catch(()=>{
     if(player===clip){stop();$("#notice").textContent="Unable to play the next word. Try the individual word controls."}
   });
 }
 clip.onended=()=>{
   labels[at++].classList.remove("speaking");
   setTimeout(next,180);
 };
 next();
}

function workshop(){
 heading("Workshop");
 const groups=DATA.workshop;
 const pages=Object.keys(groups);
 const titles={explain:"Explain an idea",transfer:"Words in context",specialist:"Field cases"};
 state.workshop??={};
 view.innerHTML='<div class="links" id="series"></div><div class="grid library"><div><p class="muted" id="done"></p><div class="list" id="workMenu"></div></div><article id="exercise" class="panel"></article></div>';
 const menu=$("#workMenu"),card=$("#exercise");
 function openGroup(name){
   const tasks=groups[name];
   $("#series").innerHTML=pages.map(id=>'<button data-group="'+id+'" aria-pressed="'+(id===name)+'">'+safe(titles[id])+'</button>').join("");
   $("#series").querySelectorAll("button").forEach(b=>b.onclick=()=>openGroup(b.dataset.group));
   let index=Math.max(0,tasks.findIndex(t=>!state.workshop[t.id]));
   function progress(){
     $("#done").textContent=tasks.filter(t=>state.workshop[t.id]).length+" / "+tasks.length+" understood";
     menu.innerHTML=tasks.map((t,i)=>'<button data-open="'+i+'" aria-pressed="'+(i===index)+'"><b>'+t.id+' · '+safe(t.field)+'</b><span>'+(state.workshop[t.id]?"✓":"→")+'</span></button>').join("");
     for(const b of menu.querySelectorAll("button"))b.onclick=()=>{index=Number(b.dataset.open);draw(true)};
     const selected=menu.querySelector("[aria-pressed=true]");
     const top=selected.getBoundingClientRect().top-menu.getBoundingClientRect().top;
     if(top<0||top+selected.offsetHeight>menu.clientHeight)menu.scrollTop+=top;
   }
   function draw(focus){
     stop();progress();
     const task=tasks[index];
     card.innerHTML='<small>'+task.id+' · '+safe(task.field)+'</small><h2 tabindex="-1">What’s happening?</h2>'+
       '<p>Listen or tap a word for help. Explain the passage aloud before you choose.</p>'+
       task.lines.map((id,i)=>{
         const r=records.get(id);
         const role=task.speakers?'<small>'+task.speakers[i]+' · </small>':"";
         return '<section><div class="line">'+role+r.text.split(/\s+/).map((token,j)=>'<button data-term="'+r.words[j]+'">'+safe(token)+'</button>').join(" ")+'</div>'+listen(id).replace('</div>','<button data-words="'+id+'">Word by word</button></div>')+'</section>';
       }).join("")+'<div id="definition" class="muted" role="status"></div><hr><h3>'+safe(task.prompt)+'</h3>'+
       '<div class="choices">'+task.options.map((x,i)=>'<button data-response="'+i+'">'+safe(x)+'</button>').join("")+'</div>'+
       '<div role="status" id="reason"></div><button hidden id="move" class="primary">Continue</button>';
     for(const b of card.querySelectorAll("[data-words]"))b.onclick=()=>readWords(b);
     for(const button of card.querySelectorAll("[data-term]"))button.onclick=()=>{
       const w=words.get(button.dataset.term), box=$("#definition");
       box.innerHTML='<b>'+safe(w.form)+'</b> '+safe(w.ipa)+' · '+safe(w.senses.join(" / "))+' · '+safe(w.status)+listen(w.id);
       button.closest(".line").after(box);
     };
     const choices=card.querySelectorAll("[data-response]");
     for(const button of choices)button.onclick=()=>{
       if(Number(button.dataset.response)!==task.correct){
         $("#reason").textContent=task.clue+" Try another reading.";
         return;
       }
       state.workshop[task.id]=true;save();progress();
       for(const b of choices)b.disabled=true;
       button.classList.add("selected");
       $("#reason").innerHTML='<h3>'+safe(task.title)+'</h3><p>'+safe(task.model)+'</p><details><summary>Compare each line</summary>'+task.lines.map(id=>example(records.get(id))).join("")+'</details>';
       if(task.terms?.length)$("#reason").insertAdjacentHTML("beforeend",'<p>Related words</p>'+familyLinks(task.terms));
       $("#move").hidden=false;
       $("#move").textContent=tasks.every(t=>state.workshop[t.id])?"Review another passage":"Next passage";
     };
     $("#move").onclick=()=>{
       const next=tasks.findIndex(t=>!state.workshop[t.id]);
       index=next<0?(index+1)%tasks.length:next;draw(true);
     };
     if(focus){card.scrollIntoView({block:"start"});card.querySelector("h2").focus({preventScroll:true})}
   }
   draw(false);
 }
 openGroup(pages[0]);
}
