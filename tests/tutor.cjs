const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const read=name=>fs.readFileSync("web/"+name+".js","utf8");
const {coach,data}=vm.runInNewContext(read("data")+"\n"+read("tutor")+"\n;({coach:makeTutor(DATA),data:DATA})");
const citations=new Set([...data.words,...data.rules].map(r=>r.id));
const trials=[
 ["Ka es lun?","G12"],["Mi nu ra tala.","G20"],["Mi ra ra tala","G20"],
 ["Mi tor mai tala","G20"],["Mi ne lu tala","G15"],["Li ti vela mae?","G22"],
 ["Mi sena li ti tala, rena?","G31"],["Ri tu teli","G19"],["Mi es mei mavi.","G29"],
 ["Mira rei tala tau es nai.","G30"]
];
for(const [phrase,id] of trials){
 const result=coach.analyze(phrase);
 assert.equal(result.kind,"repair",phrase);
 assert.ok(result.refs.includes(id),phrase);
}
for(const scene of data.dialogues)for(const turn of scene.turns){
 const line=coach.records.get(turn.split(" ")[1]);
 const result=coach.analyze(line.text);
 assert.equal(result.kind,"match",line.text);
 assert.ok(result.refs.length&&result.refs.every(id=>citations.has(id)));
}
for(const phrase of ["Mi lira? Ti","Soltala"])assert.equal(coach.analyze(phrase).kind,"uncertain");
assert.equal(coach.analyze("Mi xyzz").kind,"unknown");
assert.equal(coach.analyze("Li ti sena kai sa tala?").kind,"open");
assert.equal(coach.respond("Mi es Rina","D1174").reply.id,"D1175");
assert.equal(coach.respond("Mi ra kira teli").reply.text,"Ka ti ra kira teli?");
assert.equal(coach.respond("Mi es norel").reply.text,"Kai ti es norel?");
assert.equal(coach.respond("Mi es en muneko").reply.text,"Li ti es en muneko mali rena?");

assert.equal(coach.analyze("Lai tena mukoten.").kind,"uncertain");
assert.ok(coach.analyze("Lomi sera nilun.").refs.includes("G36"));
