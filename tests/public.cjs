const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const data = vm.runInNewContext(fs.readFileSync("web/data.js","utf8")+"\nDATA");
const records = new Map(data.corpus.map(r=>[r.id,r]));
const audio = JSON.parse(fs.readFileSync("web/audio.json"));
const expected = [
  "Show a library card","Meeting room at 09:30","The friend speaks slowly",
  "The office employee","The place only","A volunteer",
  "An email","09:00","Read maps and speak Elarin",
  "Right","07:06","On the train"
];
assert.equal(data.publicLife.length,expected.length);
for (const [i,task] of data.publicLife.entries()){
  assert.equal(task.options[task.correct],expected[i],task.id);
  for(const id of [...task.lines,task.extend]){
    const row=records.get(id);
    assert.equal(audio[id][0],row.text,id);
    assert.ok(row.status==="proposed"&&row.origin==="new",id);
  }
}
