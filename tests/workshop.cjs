const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const contents=path=>fs.readFileSync(path,"utf8");
const {data,makeIndex}=vm.runInNewContext(contents("web/data.js")+
  '\nconst topic=w=>w.topic||"Founding and core vocabulary";\n'+contents("web/search.js")+
  '\n;({data:DATA,makeIndex})');
const index=makeIndex(data.words,data.corpus);
const audio=JSON.parse(contents("web/audio.json"));
const records=new Map(data.corpus.map(x=>[x.id,x]));
assert.equal(index.search("","","","accepted").length,15000);
assert.equal(index.search("","","","unresolved").length,1);
assert.equal(index.search("   MoON  ")[0].id,"L002");
assert.equal(index.search("l019")[0].form,"Elarin");
assert.ok(index.parts.get("L001").includes("L013"));
assert.ok(index.usage.get("L013").some(r=>r.id==="D116"));
assert.equal(index.search("solmir","","core").some(w=>w.id==="L013"),false);
for(const [group,items] of Object.entries(data.workshop)){
  const seen=new Set();
  for(const item of items){
    assert.ok(!seen.has(item.id));
    seen.add(item.id);
    if(group==="explain")assert.ok(item.terms?.length>=2);
    for(const id of item.terms||[])assert.ok(audio[id]);
    assert.ok(item.model&&item.prompt&&item.clue);
    assert.equal(new Set(item.options).size,3);
    assert.ok(item.options[item.correct]);
    for(const id of item.lines)assert.equal(audio[id][0],records.get(id).text,id);
  }
  console.log(group,seen.size);
}
const gaps=index.search("","","","","gap");
assert.ok(gaps.length>0);
const gapTable=contents("generated/gaps.md");
const written=new Set([...gapTable.matchAll(/^\|\[(L\d+)\]/gm)].map(m=>m[1]));
assert.equal(gaps.length,written.size);
assert.ok(gaps.every(w=>written.has(w.id)));
const shared=index.search("","","","","shared");
assert.ok(shared.some(w=>w.id==="L579"));
assert.ok(shared.every(w=>index.synonyms(w).every(k=>k!==w.id)));
for(const group of data.notes){
  for(const id of group.ids)assert.ok(index.search(id)[0].id===id);
}

const ambiguous=data.words.filter(w=>index.splits(w).length).map(w=>w.id);
const boundaries=contents("generated/coverage.md").split("## Competing boundaries")[1].split("## Shared English senses")[0];
assert.equal(ambiguous.length,[...boundaries.matchAll(/elarin\.md#L\d+/g)].length);
assert.ok(ambiguous.every(id=>boundaries.includes("elarin.md#"+id+")")));
