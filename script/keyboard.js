const letters="aeiouklmnrstvhé", signs=letters+"^ \n?!.,-:'0123456789";
const mark=String.fromCharCode(0xe010);
function toNative(input){
  return Array.from(input,c=>{
    if(c===" "||c==="\n")return c;
    let n=signs.indexOf(c.toLowerCase());
    if(n===-1||n===15||c.toUpperCase()!==signs[n].toUpperCase())throw Error("Unsupported character "+JSON.stringify(c));
    return (c!==signs[n]?mark:"")+String.fromCharCode(0xe001+n);
  }).join("");
}
function toLatin(input){
  let result="", upper=false;
  for(const c of input){
    if(c===mark&&!upper){upper=true;continue}
    const n=c.charCodeAt(0)-0xe001;
    const value=c===" "||c==="\n"?c:signs[n];
    if(!value||value==="^"||(upper&&!letters.includes(value))||(![" ","\n"].includes(c)&&[16,17].includes(n)))throw Error("Expected an Orbit character");
    result+=upper?value.toUpperCase():value;
    upper=false;
  }
  if(upper)throw Error("Capital mark needs a letter");
  return result;
}
function keyboard(host){
  host.innerHTML=`<label>Latin spelling<textarea rows="3" spellcheck="false">Selai, rena!</textarea></label>
  <label>Orbit script<textarea class="orbit" rows="3" spellcheck="false"></textarea></label>
  <p role="status"></p><div class="keys"></div><button data-copy>Copy Orbit</button> <button data-clear>Clear</button>`;
  const [a,b]=host.querySelectorAll("textarea"), status=host.querySelector("p"), keys=host.querySelector(".keys");
  let shift=false, editingNative=false;
  a.onfocus=()=>editingNative=false;
  b.onfocus=()=>editingNative=true;
  function sync(from,to,convert){
    try{to.value=convert(from.value);status.textContent=""}
    catch(e){to.value="";status.textContent=e.message}
  }
  a.oninput=()=>sync(a,b,toNative);
  b.oninput=()=>sync(b,a,toLatin);
  a.oninput();
  function draw(){
    keys.replaceChildren();
    for(const chars of [letters.slice(0,8),letters.slice(8),"0123456789","?!.,-:'",["Shift","Space","Enter","Delete"]]){
      const row=document.createElement("div");
      for(const ch of chars){
        const key=document.createElement("button"), v=shift?ch.toUpperCase():ch;
        key.textContent=ch.length===1?v:ch;
        if(ch==="Shift")key.setAttribute("aria-pressed",shift);
        key.onclick=()=>{
          if(ch==="Shift"){shift=!shift;draw();return}
          if(editingNative){
            try{
              toLatin(b.value);
              const offset=i=>toLatin(b.value.slice(0,i).replace(/\ue010$/,"")).length;
              a.setSelectionRange(offset(b.selectionStart),offset(b.selectionEnd));
            }catch{status.textContent="Correct the native text or clear it first.";return}
            editingNative=false;
          }
          if(ch==="Delete"&&a.selectionStart===a.selectionEnd)a.selectionStart=Math.max(0,a.selectionStart-1);
          a.setRangeText(({Space:" ",Enter:"\n",Delete:""})[ch]??v,a.selectionStart,a.selectionEnd,"end");
          a.oninput();shift=false;draw();
        };
        row.append(key);
      }
      keys.append(row);
    }
  }
  draw();
  host.querySelector("[data-clear]").onclick=()=>{a.value="";a.oninput()};
  host.querySelector("[data-copy]").onclick=async()=>{
    if(!b.value)return;
    try{await navigator.clipboard.writeText(b.value);status.textContent="Copied Orbit text"}
    catch{b.select();status.textContent="Use your device’s Copy command"}
  };
}
