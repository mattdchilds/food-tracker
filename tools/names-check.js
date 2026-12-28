// node tools/names-check.js: does every function the app calls exist?
// One deleted by mistake breaks only the screens that call it, and only once they
// are opened: on 2026-12-24 Goals, Library and the assistant were dead for an evening.
const path=require('path');
const html=require('fs').readFileSync(process.argv[2]||path.join(__dirname,'../docs/index.html'),'utf8');
const code=html.slice(html.indexOf('<script>'), html.lastIndexOf('</script>'))
  .replace(/^\s*\/\/.*$/gm,'').replace(/\s\/\/ .*$/gm,'').replace(/\/\*[^]*?\*\//g,'');
const known=new Set([...code.matchAll(/(?:function|const|let|class)\s+([\w$]+)/g),  // declared
  ...code.matchAll(/[,;{]\s*(?:async )?([\w$]+)\s*(?:=(?!=)|\([\w$,\s]*\)\s*\{)/g),  // const a=1, b=2; a method of an object
  ...code.matchAll(/([\w$]+)\s*=>/g)].map(m=>m[1]));
for(const m of code.matchAll(/\(([\w$\s,={}\[\]]*)\)\s*(?:=>|\{)/g))                    // parameters
  for(const n of m[1].match(/[\w$]+/g)||[]) known.add(n);
const notOurs=new Set(('if for while switch catch return function async super '      // the language
  +'alert confirm scrollTo matchMedia Option Worker createImageBitmap CloseWatcher '                                                  // the browser
  +'_ '                                                                       // in a pattern: /_(asc|desc)$/
  +'var minmax repeat url translate rotate calc').split(' '));                       // CSS
const lost=new Map();
for(const m of code.matchAll(/(?<![\w$.^'-])([A-Za-z_$][\w$]*)\(/g)){
  const n=m[1];
  if(!known.has(n)&&!notOurs.has(n)&&!(n in globalThis)) lost.set(n,(lost.get(n)||0)+1);
}
for(const [n,k] of lost) console.log(`${n}() is called ${k} times and does not exist`);
console.log(lost.size?'WRONG':'OK: every function that is called exists');
process.exitCode=lost.size?1:0;
