import base64
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "examples/starlight"
ART = ("station", "cafe", "letter", "night", "maya", "iris", "owen", "archive", "signal", "pier", "festival", "elena_north", "maya_date", "iris_date")
def read(path):
    return (ROOT / path).read_text(encoding="utf-8")
def literal(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"Engine packaging contract changed: {old[:70]}")
    return source.replace(old,new,1)

def build():
    story=json.loads((DEMO/"story.json").read_text())
    nodes=story["nodes"]
    pending=[story["meta"]["start"]]
    reached=set()
    while pending:
        node_id=pending.pop()
        if node_id in reached: continue
        node=nodes[node_id]
        reached.add(node_id)
        if node.get("bg") and node["bg"] not in ART: raise ValueError(node_id)
        pending.extend(node[k] for k in ("next","else") if k in node)
        pending.extend(c["next"] for k in ("choice","branches") for c in node.get(k,[]))
        if node.get("type")!="ending" and not any(k in node for k in ("next","choice","branches")): raise ValueError(node_id)
    if reached!=set(nodes): raise ValueError("Unreachable story nodes")
    art={}
    hashes=set()
    provenance=json.loads((DEMO/'assets/provenance.json').read_text())['assets']
    expected={row['name']:row['sha256'] for row in provenance}
    if len(provenance)!=len(ART) or set(expected)!=set(ART): raise ValueError('Incomplete asset provenance')
    for name in ART:
        raw=(DEMO/"assets"/f"{name}.webp").read_bytes()
        if raw[:4]!=b"RIFF" or raw[8:12]!=b"WEBP": raise ValueError(name)
        digest=hashlib.sha256(raw).hexdigest()
        if digest!=expected[name]: raise ValueError("Asset provenance mismatch: "+name)
        if digest in hashes: raise ValueError("Duplicate art")
        hashes.add(digest)
        art[name]="data:image/webp;base64,"+base64.b64encode(raw).decode()
    html=read("index.html").replace('lang="zh-CN"','lang="en"').replace("Galgame Web Engine Demo","Starlight Signal").replace("GALGAME WEB ENGINE","THE LAST STATION").replace("Visual Novel Starter<br><small>Four Routes Demo</small>","Starlight<br>Signal").replace("Zero-build browser visual novel starter · JSON routes · sprites · save/load · gallery.","Three lives. One last train. A town at a crossroads.").replace("v1.2.3-oss · OPEN SOURCE STARTER","v2.0 · Offline edition")
    html=re.sub(r" / [\u3400-\u9fff]+","",html)
    html=html.replace("林夏","Trust").replace("苏晴","").replace("艾米","").replace("顾宁","")
    html=html.replace("Gallery / CG","Gallery").replace("Characters","Characters")
    css=read("css/game.css")+"\n"+(DEMO/"theme.css").read_text()
    html=replace_once(html,'<link rel="stylesheet" href="css/game.css?v=oss">',"<style>"+css+"</style>")
    srcs=[read("js/"+x) for x in ("engine-art.js","engine-state2.js","engine-story.js","engine-ui.js","engine-boot.js")]
    srcs[0]=srcs[0].replace("galgame_web_engine_oss_","starlight_signal_v2_")
    srcs[0]+="\nconst STARLIGHT_ART="+literal(art)+";\nObject.assign(ASSETS,STARLIGHT_ART,{title:STARLIGHT_ART.station});\n"
    srcs[2]=replace_once(srcs[2],"function startGame(){","function startGame(){\n  stateStack=[];stopTyping();clearTimeout(autoTimer);autoMode=false;skipMode=false;")
    srcs[2]=replace_once(srcs[2],'setBg(ASSETS.title,{})','setBg("title",{})')
    srcs[2]=replace_once(srcs[2],'go(story.meta.start,true,true)','go(story.meta.start,true,false)')
    srcs[3]=replace_once(srcs[3],'go(ch.start,true,true)','go(ch.start,true,false)')
    srcs[3]=replace_once(srcs[3],'const speed=$("speedRange"),rain=$("rainRange"),bgm=$("bgmRange"),sfx=$("sfxRange");','const speed=$("speedRange"),rain=$("rainRange"),bgm=$("bgmRange"),sfx=$("sfxRange");bgm.closest(".settingsRow").hidden=true;sfx.closest(".settingsRow").hidden=true;')

    srcs[2]=replace_once(srcs[2],'applyEffects(item.effects);go(item.next)','const before=captureState();applyEffects(item.effects);go(item.next);if(stateStack.length)stateStack[stateStack.length-1]=before')
    srcs[2]=replace_once(srcs[2],'applyEffects(fallback.effects);go(fallback.next)','const before=captureState();applyEffects(fallback.effects);go(fallback.next);if(stateStack.length)stateStack[stateStack.length-1]=before')
    srcs[2]=replace_once(srcs[2],'  restoreState(s);\n  showGame();','  stateStack=[];stopTyping();clearTimeout(autoTimer);toggleSkip(false);autoMode=false;restoreState(s);\n  showGame();')
    srcs[2]=replace_once(srcs[2],'busy=false;autoMode=false;clearTimeout(autoTimer);stopTyping();','busy=false;autoMode=false;toggleSkip(false);clearTimeout(autoTimer);stopTyping();')
    srcs[2]=srcs[2].replace('autoMode=false;skipMode=false;\n  current=null','autoMode=false;toggleSkip(false);$("autoBtn").classList.remove("active");\n  current=null')
    srcs[1]=replace_once(srcs[1],'rainSceneFactor=rainFactors[key] ?? .22;','rainSceneFactor=({station:.75,cafe:.15,letter:.12,dawn:0,night:.4,title:.5,maya:.15,iris:.1,owen:.15,archive:.1,signal:.15,pier:.2,festival:0,elena_north:0,maya_date:0,iris_date:0})[key] ?? rainFactors[key] ?? 0;')

    srcs[4]=replace_once(srcs[4],'''const r=await fetch(storyUrl,{cache:"no-store"});
    if(!r.ok)throw new Error(`HTTP ${r.status}`);
    story=await r.json();nodes=story.nodes;''','story=STARLIGHT_STORY;nodes=story.nodes;')
    srcs[4]=replace_once(srcs[4],'setBg(ASSETS.title,{})','setBg("title",{})')
    srcs[4]=replace_once(srcs[4],'boot();','const STARLIGHT_STORY='+literal(story)+';\nboot();')
    srcs[3]+='\nopenGallery=function(){const labels={station:"Bellweather Station",cafe:"Elena",letter:"The letter",night:"After the train",maya:"Maya",iris:"Iris",owen:"Owen",archive:"The archive",signal:"The signal office",pier:"The pier",festival:"Lantern festival",elena_north:"A sky we share",maya_date:"The next table",iris_date:"An unwritten chapter"};const shown=new Set([...seen].map(id=>nodes[id]?.bg));shown.add("station");openModal("Gallery",`<div class="galleryGrid">${Object.keys(STARLIGHT_ART).map(k=>shown.has(k)?`<div class="galleryItem"><img src="${STARLIGHT_ART[k]}" alt="${labels[k]}"><div class="galleryLabel">${labels[k]}</div></div>`:`<div class="galleryItem locked">Locked</div>`).join("")}</div>`)};\n'
    srcs[3]+='\nopenCharacters=function(){openModal("Characters",`<div class="profileGrid">${story.meta.characters.map(c=>`<div class="profileCard"><img src="${STARLIGHT_ART[c.portrait]}" alt="${escapeHtml(c.name)}"><h3>${escapeHtml(c.name)}</h3><p>${escapeHtml(c.bio)}</p></div>`).join("")}</div>`)};\n'
    script="\n".join(srcs)
    script=script.replace("localStorage","starlightStorage")
    script='const starlightStorage=(()=>{try{const s=window.localStorage;s.setItem("starlight_test","1");s.removeItem("starlight_test");return s}catch{const m=new Map();return {getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}}})();\n'+script
    translations={"已自动保存":"Autosaved","已保存":"Saved","已读取":"Loaded","已自动恢复剧情":"Story recovered","选择你的回答":"Choose your reply","点击继续":"Click to continue","SKIP · 已读":"SKIP · Read","为什么会到这里：":"Why this ending: ","路线结局":"Ending","已恢复选择项":"Choices restored","剧情状态异常 · 点击恢复":"Story state needs recovery","恢复到上一个节点":"Return to previous scene","还没有对话记录。":"No dialogue yet.","对话记录":"History","文字速度":"Text speed","环境雨声":"Rain ambience","音效":"Sound effects","清除全部存档与解锁":"Reset saves and unlocks","清除全部存档、CG 和结局解锁？":"Reset all saves and unlocks?","已清除":"Reset complete","设定":"Settings","保存游戏":"Save game","读取游戏":"Load game","存档":"Slot","空":"Empty","保存":"Save","读取":"Load","删除":"Delete","自动播放 开":"Auto on","自动播放 关":"Auto off","跳过已读 开":"Skip read on","跳过已读 关":"Skip read off","没有更早的画面":"No earlier scene","回退一幕":"Previous scene","结局一览":"Endings","已读节点":"Scenes read","选择次数":"Choices made","已解锁":"Unlocked","尚未抵达":"Not reached","结局":"Endings","该章节尚未解锁":"Chapter locked","继续游戏后解锁":"Play to unlock","章节选择":"Chapters","继续":"Continue","？？？":"???","v1.2.3-oss":"v2.0"}
    for old,new in sorted(translations.items(),key=lambda x:-len(x[0])): script=script.replace(old,new)
    script=script.replace("无法载入 story/story.json","Could not load story").replace("请用 start.sh 启动，不要直接双击 index.html。","Try opening this file in a current browser.")
    if re.search(r"</script",script,re.I): raise ValueError("Unsafe inline script")
    html=replace_once(html,'<script src="js/engine.js?v=oss"></script>',"<script>\n"+script+"\n</script>")
    html=html.replace("<!doctype html>","<!doctype html>\n<!--\n"+read("LICENSE")+"\nArtwork: locally rendered for free engine evaluation; no additional commercial-use grant. See example documentation.\n-->")
    if re.search(r"<(?:script|link)\b[^>]*(?:src|href)=",html,re.I): raise ValueError("External dependency")
    (DEMO/"Starlight-Signal.html").write_text(html,encoding="utf-8")
    print(f"Built {len(nodes)} nodes, {sum(n.get('type')=='ending' for n in nodes.values())} endings, {len(art)} embedded images; {len(html.encode())} bytes")

if __name__=="__main__": build()
