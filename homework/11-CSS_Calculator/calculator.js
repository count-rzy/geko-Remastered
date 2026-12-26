const display = document.querySelector('#display');
let text = '0', saved = null, operation = null, fresh = false;
function calculate(a,b,op){if(op==='÷')return b===0?NaN:a/b;if(op==='×')return a*b;if(op==='−')return a-b;return a+b;}
function press(key){
 if(key==='AC'){text='0';saved=null;operation=null;fresh=false;}
 else if(key==='+/−'){text=String(-Number(text));}
 else if(key==='%'){text=String(Number(text)/100);}
 else if('0123456789'.includes(key)){text=fresh||text==='0'||text==='Error'?key:text+key;fresh=false;}
 else if(key==='.'){if(fresh||text==='Error'){text='0';fresh=false;}if(!text.includes('.'))text+='.';}
 else if(['+','−','×','÷','='].includes(key)){
  const value=Number(text);
  if(operation!==null&&saved!==null&&!fresh){const result=calculate(saved,value,operation);text=Number.isFinite(result)?String(Number(result.toPrecision(12))):'Error';}
  saved=Number(text);operation=key==='='?null:key;fresh=true;
 }
 display.textContent=text;
}
document.querySelector('.keys').addEventListener('click',e=>{const button=e.target.closest('button');if(button)press(button.dataset.key);});
document.addEventListener('keydown',e=>{const map={'Enter':'=','Escape':'AC','*':'×','/':'÷','-':'−'};const k=map[e.key]||e.key;if('0123456789.'.includes(k)||['=','AC','×','÷','−','+','%'].includes(k)){e.preventDefault();press(k);}});
