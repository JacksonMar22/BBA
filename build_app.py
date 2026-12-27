# Builds the standalone Home Screen app (docs/, served by GitHub Pages) from index.html.
import re, pathlib
root = pathlib.Path(__file__).parent
s = (root / 'index.html').read_text()

def R(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)

R('<meta name="apple-mobile-web-app-capable" content="yes">',
  '''<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Bench">
<meta name="theme-color" content="#0c0d10">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" href="icon-192.png">''')
R('<title>Bench play tracker</title>', '<title>Bench Tracker</title>')
R('  <claude-share></claude-share>\n', '')
R(' id="dlBtn" hidden>Download CSV</button>', ' id="dlBtn">Save CSV</button>')
R("case 'dl':dl?.save({filename:`${G.date} ${S.cfg.us} vs ${G.them}.csv`.replace(/[\\\\/:*?\"<>|]/g,'-'),data:csv()}).catch(()=>{});break;",
  "case 'dl':saveFile(`${G.date} ${S.cfg.us} vs ${G.them}.csv`.replace(/[\\\\/:*?\"<>|]/g,'-'),csv(),'text/csv');break;\n  case 'backup':backup();break;\n  case 'restore':$('restoreFile').click();break;")

# backup / restore in Settings
R('<div class="acts"><button class="btn ghost" type="button" data-a="close">Cancel</button><button class="btn" value="ok">Save</button></div>\n  </form>\n</dialog>\n\n<dialog id="dNew">',
  '''<h3>Backup</h3>
    <p class="mute" id="bkInfo">Games are saved on this iPad. Back up now and then to keep a copy in Files, email or AirDrop.</p>
    <div class="row"><button class="btn ghost" type="button" data-a="backup">Back up all games</button><button class="btn ghost" type="button" data-a="restore">Restore from backup</button></div>
    <input type="file" id="restoreFile" accept=".json,application/json" hidden>
    <div class="acts"><button class="btn ghost" type="button" data-a="close">Cancel</button><button class="btn" value="ok">Save</button></div>
  </form>
</dialog>

<dialog id="dNew">''')

# replace Claude account sync with local-only start
i = s.index('async function connect(){'); j = s.index('/* ---------- boot ---------- */')
s = s[:i] + r'''async function saveFile(name,text,type){
 const blob=new Blob([text],{type});
 try{const f=new File([blob],name,{type});if(navigator.canShare&&navigator.canShare({files:[f]})){await navigator.share({files:[f],title:name});return true}}catch(e){if(e&&e.name==='AbortError')return false}
 const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},2000);return true;
}
async function backup(){
 const games={};try{for(let i=0;i<localStorage.length;i++){const k=localStorage.key(i);if(k.startsWith('bench.g.'))games[k.slice(8)]=localStorage.getItem(k)}}catch(e){}
 const data=JSON.stringify({app:'bench-tracker',v:1,at:new Date().toString(),S,games});
 const ok=await saveFile(`Bench backup ${today()}.json`,data,'application/json');
 if(ok){S.lastBackup=today();save();showBk();toast('Backup ready. Save it to Files or send it to yourself.')}
}
function showBk(){const el=$('bkInfo');if(el)el.textContent=(S.lastBackup?'Last backup: '+niceDate(S.lastBackup)+'. ':'No backup yet. ')+'Games are saved on this iPad. Back up now and then to keep a copy in Files, email or AirDrop.'}
document.addEventListener('change',async ev=>{
 if(ev.target.id!=='restoreFile')return;
 const f=ev.target.files&&ev.target.files[0];ev.target.value='';if(!f)return;
 try{const d=JSON.parse(await f.text());if(d.app!=='bench-tracker'||!d.S||!d.S.game)throw 0;
  archive();
  for(const[id,body]of Object.entries(d.games||{}))localStorage.setItem('bench.g.'+id,body);
  const keep=S.past;S=d.S;const ids=new Set(S.past.map(g=>g.id));for(const g of keep)if(!ids.has(g.id))S.past.push(g);
  G=S.game;hist=[];$('dSet').close();save();render();toast('Restored '+S.past.length+' saved games')}
 catch(e){toast('That file is not a Bench Tracker backup')}
});
async function connect(){
 try{await navigator.storage?.persist?.()}catch(e){}
 if('serviceWorker' in navigator&&location.protocol!=='file:')navigator.serviceWorker.register('sw.js').catch(()=>{});
}

''' + s[j:]
R("case 'settings':{const c=S.cfg;", "case 'settings':{showBk();const c=S.cfg;")
s = s.replace('<meta name="claude:search"', '<meta name="description"')
(root / 'docs' / 'index.html').write_text(s)
print('built', len(s))
