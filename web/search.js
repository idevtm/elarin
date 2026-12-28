"use strict";

// Keep the same word objects as the offline bundle. Build lookup lists just once.
function makeIndex(entries,corpus){
 const parts=new Map(),usage=new Map(),fields=new Map();
 function append(map,id,value){
   if(!map.has(id))map.set(id,[]);
   map.get(id).push(value);
 }
 for(const word of entries){
   for(const id of new Set(word.parts))append(parts,id,word.id);
   const names=[word.form,word.id,...word.senses];
   if(word.id==="L044")names.push("my","your");
   fields.set(word.id,names.map(s=>s.toLowerCase().normalize()));
 }
 for(const row of corpus)for(const id of new Set(row.words))append(usage,id,row);
 function search(query,category,family,status){
   const q=query.toLowerCase().trim().normalize(),buckets=[[],[],[]];
   for(const w of entries){
     if(category&&topic(w)!==category||family&&family!==w.family||status&&w.status!==status)continue;
     let rank=q?3:0;
     if(q)for(const field of fields.get(w.id)){
       if(field===q){rank=0;break}
       if(field.startsWith(q))rank=1;
       else if(rank>2&&field.includes(q))rank=2;
     }
     if(rank<3)buckets[rank].push(w);
   }
   return buckets[0].concat(buckets[1],buckets[2]);
 }
 return {search,parts,usage};
}
