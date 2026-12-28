const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const {toLatin,toNative}=vm.runInNewContext(fs.readFileSync("script/keyboard.js","utf8")+";({toLatin,toNative})");
const samples=JSON.parse(fs.readFileSync("script/examples.json"));
for(const row of JSON.parse(fs.readFileSync("data/corpus.json"))){
 const ids=samples[row.id].map(g=>g==="A17"?" ":g==="A18"?"\n":String.fromCharCode(0xe000+Number(g.slice(1)))).join("");
 assert.equal(toNative(row.text),ids);
 assert.equal(toLatin(ids),row.text);
}
for(const bad of ["^","b","🌙"])assert.throws(()=>toNative(bad));
for(const bad of ["a","\ue010","\ue010\ue01a"])assert.throws(()=>toLatin(bad));
