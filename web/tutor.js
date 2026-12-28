"use strict";
// The index stays local. Only complete examples can supply a translation.
function makeTutor(data){
 const forms=new Map(data.words.map(w=>[w.form.toLowerCase(),w]));
 const records=new Map(data.corpus.map(r=>[r.id,r]));
 const tokenize=s=>s.normalize("NFC").toLowerCase().split(/[\s.,?!:;]+/u).filter(Boolean);
 const canonical=s=>s.normalize("NFC").toLowerCase().trim().replace(/[.?!]+$/,"")
   .replace(/\s*([.,!?:;])\s*/gu,"$1 ").replace(/\s+/gu," ").trim();
 const model=data.corpus.filter(r=>r.words && r.status!=="retired");
 const prompts=new Map();
 for(const pattern of data.practice){
   for(const [form,sense] of Object.entries(data.slots[pattern.slots])){
     prompts.set(pattern.pattern.replace("*",form),{
       text:pattern.reply.replace("*",form),english:pattern.english.replace("{item}",sense),
       rules:pattern.rules
     });
   }
 }
 const exact=new Map(),index=new Map(),replies=new Map();
 for(const r of model){
   const key=canonical(r.text);
   exact.set(key,r);
   for(const token of new Set(tokenize(key))){
     if(!index.has(token))index.set(token,[]);
     index.get(token).push(r);
   }
 }
 for(const scene of data.dialogues){
   const turns=scene.turns.map(t=>t.split(" "));
   turns.slice(1).forEach(([role,id],i)=>{
     if(role!==turns[i][0])replies.set(canonical(records.get(turns[i][1]).text),id);
   });
 }
 function nearby(tokens){
   const scores=new Map();
   for(const t of new Set(tokens)){
     const matches=index.get(t)||[];
     const weight=Math.log((model.length+1)/(matches.length+1));
     for(const r of matches)scores.set(r,(scores.get(r)||0)+weight/Math.sqrt(r.words.length));
   }
   return [...scores].sort((a,b)=>b[1]-a[1])[0]?.[0];
 }
 function suggestions(t){
   // A conservative single insertion, deletion or substitution.
   if(t.length<3||t.length>30)return [];
   const hits=[];
   for(const [form,w] of forms){
     if(Math.abs(form.length-t.length)>1)continue;
     let i=0;
     while(i<form.length&&form[i]===t[i])i++;
     if(form.slice(i+Number(form.length>=t.length))===t.slice(i+Number(t.length>=form.length)))hits.push(w.id);
   }
   return hits.slice(0,4);
 }
 function analyze(text){
   const tokens=tokenize(text),key=canonical(text);
   const unknown=tokens.find(t=>!forms.has(t));
   const uncertain=tokens.find(t=>forms.get(t)?.status==="unresolved");
   if(!tokens.length)return {kind:"unknown",note:"Enter an Elarin word or sentence.",refs:[]};
   if(unknown)return {kind:"unknown",note:"I can’t identify “"+unknown+"”. Check the spelling or name. Nearby entries are possibilities only.",refs:suggestions(unknown)};
   if(uncertain)return {kind:"uncertain",note:"The analysis of “"+uncertain+"” is unresolved. I can’t grade it.",refs:[forms.get(uncertain).id]};
   const match=exact.get(key);
   if(match?.rules.includes("G36")){
     const item=data.anthology.find(p=>p.lines.includes(match.id));
     return {kind:"uncertain",note:"Possible idiom. "+match.english+" "+(item?.note||"Check the context."),refs:["G36"]};
   }
   if(match)return {kind:"match",match,note:match.english,refs:match.rules};
   const issue=(note,...refs)=>({kind:"repair",note,refs});
   if(/[.?!;]/.test(key))return {kind:"uncertain",note:"Try one sentence at a time. I can’t verify the combined reading.",refs:[]};
   if(/^ka es .+/.test(key))return issue("For location, put the subject between ka and es. Try Ka … es?","G05","G12");
   if(/^li (ka|ke|vai|meka|kai|mae|senu|senai)\b/.test(key)||(/^li /.test(key)&&/\b(vai|mae|senai|senu)\b/.test(key.split(/\b(?:sena|vae|rei)\b/)[0])))return issue("Choose a yes/no question with li or a content question without it.","G06","G22");
   if(/\bri (ena|tu|san|kar|lem|sil|nav|oru|nel|ten|min|senu|nil)\b/.test(key))
     return issue("Use one quantity. Remove ri before the count.","G19");
   const rank={ra:1,lu:1,mai:2,tor:2,nu:3,tei:3};
   if(key.split(",").some(clause=>{
     const items=tokenize(clause);
     return items.some((t,i)=>{
       const next=items[i+1];
       if(!Object.hasOwn(rank,t))return false;
       if(next==="ne"&&rank[t]===3)return true;
       const after=next==="ne"?items[i+2]:next;
       return Object.hasOwn(rank,after)&&rank[t]>=rank[after];
     });
   }))
     return issue("Check tense, modal and aspect order. Place ne before the element it negates.","G20");
   if(/\b(ne ra|ne lu)\b/.test(key))
     return issue("In a statement put tense before negation. For a separate ‘no’, add a comma.","G09","G15");
   if(tokens.includes("rei")||tokens.includes("ori")||tokens.includes("tau")){
     const tags=tokens.filter(t=>["rei","ori","tau"].includes(t)).join(" ");
     if(!/^(rei ori tau)( rei ori tau)*$/.test(tags))return issue("Each relative clause needs rei, one ori and a closing tau, in that order.","G30");
   }
   if(/\b(mei|sui|nio)\b/.test(key)&&!tokens.includes("kei"))
     return issue("For a full comparison add kei and the reference phrase.","G29");
   if(/\bsena li\b/.test(key))
     return issue("Use vae for an embedded whether-question. Li opens a direct question.","G31");
   const near=nearby(tokens);
   return {kind:"open",note:"I recognize the words. The full reading is uncertain.",refs:[...new Set(tokens.map(t=>forms.get(t).id))],near};
 }
 function respond(input,previous){
   const result=analyze(input),key=canonical(input);
   if(!["open","match"].includes(result.kind))return result;
   let id=replies.get(key);

   const reply=data.tutor.find(t=>t.inputs.includes(key));
   if(reply)id=reply.response;
   if(previous==="D104"&&["kavi","kavi lai","mi vela kavi"].includes(key))id="D1173";
   if(previous==="D1174"&&["mi es rina","nara na mi es rina"].includes(key))id="D1175";
   if(previous==="D660"&&key==="ai")id="D104";
   if(previous==="D660"&&key==="ne")id="U02";
   if(id)result.reply=records.get(id);
   else if(prompts.has(key))result.reply=prompts.get(key);

   return result;
 }
 return {analyze,respond,canonical,records};
}

function tutor(){
 heading("Conversation tutor");
 const coach=makeTutor(DATA);
 const choices=DATA.dialogues.map((s,i)=>'<option value="'+i+'">'+safe(s.title)+'</option>').join("");
 view.innerHTML=wrap('<div class="row"><label>Practice <select id="scene"><option value="">Free conversation</option>'+choices+'</select></label><button id="restartTutor">Start over</button></div>'+
 '<p class="muted">Local tutor · Working grammar. Try Selai! or type your own sentence. Uncertain readings stay open.</p>'+
 '<div id="chat" role="log" aria-label="Conversation"></div><div id="task"></div>'+
 '<form id="say"><label>Your reply<input id="reply" autocomplete="off" maxlength="400" placeholder="Type in Elarin…" required></label><button class="primary">Send</button></form><p class="muted">Leaving this page clears the exchange.</p>');
 const chat=$("#chat"),prompt=$("#task"),box=$("#reply"),scene=$("#scene");
 let turns=[],pos=0,previous=null;
 function bubble(html,who="guide"){
   const node=document.createElement("div");
   node.className=who;node.innerHTML=html;chat.append(node);
   chat.scrollTop=chat.scrollHeight;
 }
 function cite(ids){
   return [...new Set(ids)].map(id=>{
     const x=words.get(id)||DATA.rules.find(r=>r.id===id);
     if(!x)return "";
     return '<details><summary>'+id+' · '+safe(x.form||"Rule")+' · '+safe(x.status)+'</summary>'+
       (x.form?safe(x.senses.join(", "))+" "+x.ipa:rich(x.text))+'</details>';
   }).join("");
 }
 function say(r){
   previous=r.id||null;
   const audio=DATA.dialogues.some(s=>s.turns.some(t=>t.endsWith(" "+r.id)))?listen(r.id):"";
   bubble('<b>'+safe(r.text)+'</b>'+audio+'<details><summary>Translation · '+(r.id||'Practice')+'</summary>'+safe(r.english)+'</details>'+(!r.id?cite(r.rules):''));
 }
 function advance(){
   while(pos<turns.length&&turns[pos][0]==="A")say(turns[pos++][1]);
   if(pos===turns.length){
     prompt.textContent="Scene complete. "+DATA.dialogues[Number(scene.value)].try;
     box.disabled=true;$("#say button").disabled=true;
     return;
   }
   const target=turns[pos][1];
   prompt.innerHTML='<small>Your turn · role B</small><p>'+safe(target.english)+'</p><details><summary>Show model</summary>'+safe(target.text)+cite(target.rules)+'</details>';
 }
 function reset(){
   stop();pos=0;previous=null;chat.replaceChildren();prompt.replaceChildren();
   box.value="";box.disabled=false;$("#say button").disabled=false;
   if(scene.value===""){say(records.get("U01"));return}
   turns=DATA.dialogues[+scene.value].turns.map(t=>{
     const [role,id]=t.split(" ");return [role,records.get(id)];
   });
   advance();
 }
 scene.onchange=$("#restartTutor").onclick=reset;
 $("#say").onsubmit=e=>{
   e.preventDefault();
   const text=box.value.trim();if(!text)return;
   stop();bubble(safe(text),"learner");
   const start=chat.scrollHeight;
   const result=coach.respond(text,previous);
   const target=scene.value===""?null:turns[pos]?.[1];
   box.value="";
   if(target&&coach.canonical(text)===coach.canonical(target.text)){
     bubble("Matched the model."+cite(target.rules));pos++;advance();
   }else{
     bubble(safe(result.note)+cite(result.refs));
     if(target){
       bubble("Try the requested meaning again. Other phrasings may also work."+cite(target.rules));
       box.value=text;box.select();
     }else if(result.reply)say(result.reply);
     else if(result.near){
       bubble("<small>Related example · "+result.near.id+"</small>"+example(result.near)+cite(result.near.rules));
       say(records.get("D660"));
     }
     else if(result.match)bubble("Try another sentence or choose a scene.");
   }
   if(chat.scrollHeight-start>chat.clientHeight)chat.scrollTop=start;
   if(!box.disabled)box.focus();
 };
 reset();
}
