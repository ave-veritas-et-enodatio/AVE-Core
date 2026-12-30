// S5: run the page's own why() on data.json without a browser, and print the panel as text
const fs=require('fs');const [,,data,num,...kinds]=process.argv;const src=fs.readFileSync('/home/user/audit63/src3/page/index.html','utf8').split('<script>').pop().split('</script>')[0];
const body=src.slice(src.indexOf('{')+1,src.indexOf("fetch('data.json')"));const els={};const document={getElementById:i=>els[i]??=({innerHTML:''}),querySelectorAll:()=>[]};
const D0=JSON.parse(fs.readFileSync(data));
const f=new Function('document','D0','num','kinds','els',body+`;D=D0;for(const k of D.kinds)K[k.id]=k;for(const k of D.kinds)K[k.id]=merge(K[k.id]);const out=[];for(const k of (kinds.length?kinds:D.kinds.filter(x=>x.group=='kept').map(x=>x.id))){sel=[num,k];why();out.push('['+k+'] '+els.why.innerHTML.replace(/<dt>/g,'\\n   ').replace(/<\\/dt><dd>/g,': ').replace(/<\\/p>|<\\/h3>/g,' | ').replace(/<[^>]+>/g,''))}return out`);
console.log(f(document,D0,num,kinds,els).join('\n'));
