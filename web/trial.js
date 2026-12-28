"use strict";
// Attempts remain in memory. An explicit download is the only persistence.
function trialPage(){
 heading("Learning trial");
 const attempts=[];
 let current=0;
 function step(){
   const round=DATA.trials[current];
   const story=DATA.anthology.find(p=>p.id===round.story);
   view.innerHTML=wrap('<small>Round '+round.id+' · '+(current+1)+' of '+DATA.trials.length+'</small>'+
    '<h2>Arrange a meeting</h2><p>'+safe(round.task)+'</p>'+
    '<p class="muted">Use the <a href="#lessons" target="_blank" rel="noopener">lessons</a> and <a href="#dictionary" target="_blank" rel="noopener">dictionary</a> in separate tabs. Leaving or reloading this page clears the session. Use fictional details only.</p>'+
    '<form id="trial" autocomplete="off"><label>Your two lines<textarea required maxlength="1600" rows="3" name="plan"></textarea></label>'+
    '<h3>Retell '+safe(story.title)+'</h3><div id="reading"><blockquote>'+story.lines.map(id=>safe(records.get(id).text)).join("<br>")+'</blockquote>'+
    '<button type="button" id="hideStory">Hide story and retell</button></div>'+
    '<div id="recall" hidden><label>Write the events from memory in Elarin. Keep the people and their roles clear.<textarea name="story" required rows="6" maxlength="4000" disabled></textarea></label>'+
    '<label>Where did you hesitate? Optional<textarea name="friction" maxlength="1200"></textarea></label>'+
    '<button class="primary">Lock first attempt and compare</button></div></form>');
   $("#hideStory").onclick=()=>{
     $("#reading").remove();$("#recall").hidden=false;
     const area=$("#trial [name=story]");area.disabled=false;area.focus();
   };
   $("#trial").onsubmit=e=>{
     e.preventDefault();
     if(!$("#recall")||$("#recall").hidden)return;
     const values=Object.fromEntries(new FormData(e.target));
     for(const name of ["plan","story"]){
       if(!values[name].trim()){
         const field=e.target.elements[name];
         field.setCustomValidity("Please enter a response.");
         field.oninput=()=>field.setCustomValidity("");
         field.reportValidity();return;
       }
     }
     const attempt={round:round.id,storyId:round.story,method:"self",...values,checks:round.checks.map(label=>({label,met:false}))};
     attempts.push(attempt);
     view.innerHTML=wrap('<small>Round '+round.id+' · self review</small><h2>What came through?</h2>'+
       '<p>Give one point per meaning conveyed. Equivalent wording counts. A partner can check the two messages before you reveal the model.</p>'+
       '<blockquote class="verbatim">'+safe(values.plan)+'<br><br>'+safe(values.story)+'</blockquote>'+
       '<button id="revealRubric">Show review checklist</button><div id="reviewSheet" hidden>'+
       '<details><summary>Compare with one model</summary>'+round.meeting.map(id=>example(records.get(id))).join("")+
       '<p>Check the time against G25 and the location against G12. Compare the story events without requiring the same wording.</p>'+
       story.lines.map(id=>example(records.get(id))).join("")+'</details>'+
       '<p><label>Reviewed by <select id="method"><option value="self">Learner</option><option value="partner">Partner</option></select></label></p>'+
       '<div id="rubric">'+attempt.checks.map((x,i)=>'<label><input type="checkbox" value="'+i+'"> '+safe(x.label)+'</label>').join("")+'</div>'+
       '<p id="points" role="status"></p><div class="links"><button id="exportTrial">Save local report</button>'+
       '<button class="primary" id="continueTrial">'+(current===0?'Try a new scenario':'Compare rounds')+'</button></div>'+
       '<p class="muted">The report contains your answers and notes. Nothing is sent.</p></div>');
     $("#revealRubric").onclick=()=>{$("#reviewSheet").hidden=false;$("#revealRubric").hidden=true};
     $("#method").onchange=e=>attempt.method=e.target.value;
     const update=()=>$("#points").textContent=summary(attempt);
     $("#rubric").onchange=e=>{attempt.checks[+e.target.value].met=e.target.checked;update()};
     update();$("#exportTrial").onclick=download;
     $("#continueTrial").onclick=()=>{current++;if(current<DATA.trials.length)step();else finish()};
     window.scrollTo(0,0);
   };
   window.scrollTo(0,0);
 }
 function summary(a){
   const count=group=>group.filter(x=>x.met).length;
   return "Meeting "+count(a.checks.slice(0,4))+"/4 · Story "+count(a.checks.slice(4))+"/4";
 }
 function download(){
   const report={version:1,course:"M15",attempts};
   const url=URL.createObjectURL(new Blob([JSON.stringify(report,null,2)],{type:"application/json"}));
   const link=document.createElement("a");link.href=url;link.download="elarin-trial.json";link.click();
   setTimeout(()=>URL.revokeObjectURL(url),2000);
 }
 function finish(){
   view.innerHTML=wrap('<h2>Compare rounds</h2>'+attempts.map(a=>{
     const missed=a.checks.filter(x=>!x.met);
     return '<h3>Round '+a.round+' · '+summary(a)+'</h3><p>'+safe(missed.length?"Revisit "+missed.map(x=>x.label).join(" · "):"All eight points marked.")+'</p>';
   }).join("")+'<p>These scores reflect the selected reviewer’s judgment. Tasks differ by round. Revisit lessons 6 and 8 before a new attempt.</p><div class="links"><button id="exportTrial">Save local report</button><button id="clearTrial">Clear this session</button></div>');
   $("#exportTrial").onclick=download;
   $("#clearTrial").onclick=trialPage;window.scrollTo(0,0);
 }
 step();
}

function firstSteps(){
 heading("First words");
 let i=0;
 function step(){
   stop();
   if(i===DATA.first.length){
     view.innerHTML=wrap('<h2>You can greet a friend.</h2><p>Try this tiny conversation out loud. You can stop here or move on when you feel ready.</p>'+
       ['L034','D104','D105','L036','L035'].map(id=>{
         const row=words.get(id)||records.get(id);
         return '<p><b>'+safe(row.form||row.text)+'</b> · '+safe(row.english||row.senses[0])+'</p>'+listen(id);
       }).join("")+'<div class="links"><button id="restartFirst">Practice again</button><a href="#lessons">Go to lesson 1</a></div>');
     $("#restartFirst").onclick=firstSteps;
     return;
   }
   const card=DATA.first[i],row=words.get(card.id)||records.get(card.id);
   view.innerHTML=wrap('<small>Step '+(i+1)+' of '+DATA.first.length+' · No typing</small>'+
     '<h2>'+safe(row.form||row.text)+'</h2>'+listen(card.id)+'<p>'+safe(card.cue)+'</p>'+
     '<div class="links">'+card.options.map((x,j)=>'<button data-answer="'+j+'">'+safe(x)+'</button>').join("")+'</div>'+
     '<p id="help" role="status">Choose the meaning. You can listen as often as you like.</p>'+
     '<button hidden class="primary" id="nextFirst">Continue</button>');
   const buttons=view.querySelectorAll("[data-answer]");
   for(const b of buttons)b.onclick=()=>{
     if(Number(b.dataset.answer)===card.correct){
       $("#help").textContent="Yes! "+card.options[card.correct];
       b.classList.add("selected");
       for(const option of buttons)option.disabled=true;
       $("#nextFirst").hidden=false;
       $("#nextFirst").focus();
     }else $("#help").textContent=card.hint+" Try again.";
   };
   $("#nextFirst").onclick=()=>{i++;step()};
 }
 step();
}
