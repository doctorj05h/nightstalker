OUT = """
<div class=out>
<div>The ship starts aiming at an asteroid, preparing to hook it up.</div>
<div class=cy>The ore crushers work at the asteroid, grinding it down into 4 units of raw diamene.</div>
<div class=or>[Mindsim]: Captaincy experience generated: 82.</div>
<div class=gr>The ship can once again perform the Flyby maneuver.</div>
<div class=go>The ship shoots a multifield tether at an asteroid, catching it and hooking it to itself.</div>
<div class=cy>The ore crushers work at the asteroid, grinding it down into 5 units of raw diamene.</div>
<div class=cy>Your efficient ore crushers yielded an additional 1 unit.</div>
<div class=or>[Mindsim]: Captaincy experience generated: 102.</div>
<div class=or>[Mindsim]: Experience generated: 31.</div>
<div>You turn the ship to face northwest.</div>
<div class=gr>The ship can once again perform the Skip maneuver.</div>
<div class=cy>The ore crushers work at the asteroid, grinding it down into 4 units of raw diamene.</div>
<div class=or>[Mindsim]: Captaincy experience generated: 82.</div>
<div class=or>[Mindsim]: Experience generated: 25.</div>
<div class=pr>[NS] Space HUD active — 'nsui ground' to switch back.</div>
<div class=k>Hull 4009/4009  Shld 8500/8500  Cap 100%  Spd 0  Hdg NW</div>
</div>"""

BEACON = """<div class=out style="font-size:var(--fs-s)">
<div><span class=k> 1 n </span> a mineable asteroid (#8614)</div>
<div><span class=k> 1 sw</span> a mineable asteroid (#8185)</div>
<div><span class=k> 1 ne</span> a mineable asteroid (#8431)</div>
<div><span class=k>34 sw</span> a mineable asteroid (#9074)</div>
<div class=or><span class=k>48 nw</span> autofactory #22</div>
<div><span class=k>56 n </span> the Asteroid RS-4040-Clivania</div>
<div class=go><span class=k>62 w </span> checkpoint #77</div>
<div class=cy><span class=k>73 nw</span> the Asteroid Lamentation</div>
<div><span class=k>76 nw</span> a station called Omni Station</div>
<div class=or><span class=k>77 nw</span> refinery #21</div>
<div><span class=k>82 s </span> the Planet Cade</div>
</div>"""

CHAT = """<div class=tabs><div class=on>All</div><div>Clan</div><div>Crew</div><div>Faction</div><div>Local</div></div>
<div class=out style="padding:.3em .7em;font-size:var(--fs-s)">
<div class=pr>(Crew) Kelasi: tethering the next one</div>
<div class=cy>(Faction) Someone: anyone near Aleph?</div>
<div>You say, "Turn ne."</div><div>You say, "Slow."</div><div>You say, "Turn w."</div></div>"""

CREW = """<div class=out style="font-size:var(--fs-s)">
<div class=go>Vehicle for the Void</div>
<div><span class=gr>●</span> Kelasi <span class=k>captain</span></div>
<div><span class=gr>●</span> Astromech x2 <span class=k>idle</span></div>
<div><span class=k>Repair kits</span> 10</div>
<div><span class=k>Tonnage</span> 7%</div></div>"""

def bars(compact=False):
    return """
<div class=k>HULL</div><div class=bar><i style="width:100%;background:#b07a1f"></i><span>4009 / 4009</span></div>
<div class=k>SHIELD</div><div class=bar><i style="width:100%;background:#2672c9"></i><span>8500 / 8500</span></div>
<div class=k>CAPACITOR</div><div class=bar><i style="width:100%;background:#8a3fc9"></i><span>100%</span></div>"""

def compass(hot="nw"):
    cells=[("nw","↖"),("n","↑"),("ne","↗"),("w","←"),("stop","■"),("e","→"),("sw","↙"),("s","↓"),("se","↘")]
    h=""
    for d,a in cells:
        if d=="stop": h+='<div class="btn r">■<small>HALT</small></div>'
        else: h+=f'<div class="btn c{" hot" if d==hot else ""}"><span style="font-size:1.5em">{a}</span><small>{d.upper()}</small></div>'
    return f'<div class=grid style="grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr)">{h}</div>'

def btns(items, cols):
    h="".join(f'<div class="btn {c}">{t}<small>{s}</small></div>' for t,c,s in items)
    return f'<div class=grid style="grid-template-columns:repeat({cols},1fr);grid-auto-rows:1fr">{h}</div>'

MANEUVER=[("SKIP","pu","perform skip"),("FLYBY","pu","perform flyby"),("REVERSE","pu","reversethrust"),("REFLEXES","pu dim","cooldown 32s"),("180","pu","perform 180"),("OVERLOAD","pu","dist? →cmdline")]
THROTTLE=[("THRUST","g","100%"),("THRUST","g","50%"),("THRUST","g","25%"),("HALT","r","ship halt")]
MINING=[("PROBE","o","asteroid"),("TETHER","o","asteroid"),("CRUSH","o","[stop]"),("UNTETHER","o","release")]
MINING2=[("SCOOPS","o","deploy"),("COMPRESS","o","gas"),("MAT.SCAN","c","asteroid"),("DELIVER","o","mothership")]
COMBAT=[("TARGET","r","nearest"),("FIRE","r","weapon fire"),("COUNTER","y","measures"),("SHIELD","bl","side?"),("CONE","c","on/off"),("REPAIR","g","auto")]
UTIL=[("DOCK","c","ship dock"),("BEACON","c","ship beacon"),("PATH SCAN","c","obstacles"),("TRAVEL TO","c","→cmdline"),("VITALS","c","ship vitals"),("GROUND UI","pu","nsui ground")]

TOP='<div class=top><span>Connect</span><span>Triggers</span><span>Aliases</span><span>Scripts</span><span>Keys</span><span>Map</span><span>Settings</span><span class=sp><span class=mode>SPACE MODE</span></span></div>'
CMD='<div class=cmd><b>sht</b><span class=k>Mudlet command line</span><span style="margin-left:auto" class=k>N:0.138 S:0.003</span></div>'

def page(title, body):
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><title>{title}</title><link rel=stylesheet href=hud.css><script src=common.js></script></head>
<body>{TOP}{body}{CMD}<script>
document.querySelectorAll('.stars').forEach(e=>stars(e,140));
document.querySelectorAll('.radar').forEach(e=>{{radar(e);
 [[50,35,'◆','#f39a3c','ast'],[60,55,'◆','#f39a3c','ast'],[38,58,'◆','#f39a3c',''],[28,24,'▣','#f2c94c','chkpt'],[72,28,'●','#3aa0ff','Omni'],[80,70,'✕','#ff5a5a','hostile']].forEach(m=>mark(e,...m))}});
</script></body></html>"""

def P(x,y,w,h,title,inner,cls="",right=""):
    return f'<div class="p {cls}" style="left:{x}%;top:{y}%;width:{w}%;height:{h}%"><div class=h>{title}<span class=r>{right}</span></div><div class=b>{inner}</div></div>'

T, B = 4.2, 96.6   # usable band (below toolbar, above command line)

# ---------- Mock A: Helm Console ----------
helm = f'''<div style="position:absolute;inset:.5em;display:grid;grid-template-columns:22% 14% 1fr 1fr;gap:.8em">
<div><div class=k style="margin-bottom:.3em">HEADING</div><div style="height:85%">{compass()}</div></div>
<div><div class=k style="margin-bottom:.3em">THROTTLE</div><div style="height:85%">{btns(THROTTLE,1)}</div></div>
<div><div class=k style="margin-bottom:.3em">TRICKS · MINING</div><div style="height:85%">{btns(MANEUVER+MINING,2)}</div></div>
<div><div class=k style="margin-bottom:.3em">COMBAT · UTILITY</div><div style="height:85%">{btns(COMBAT[:4]+UTIL[:4]+[COMBAT[5],UTIL[5]],2)}</div></div></div>'''
sysA = f'''{bars()}<div style="display:grid;grid-template-columns:1fr 1fr;gap:.2em .8em;margin-top:.4em">
<span class=k>Speed</span><span class=gr>0 / 8</span><span class=k>Heading</span><span class=cy>NW</span>
<span class=k>Location</span><span>Aleph (191,163)</span><span class=k>Cargo</span><span class=or>142 / 400</span>
<span class=k>ShipSim</span><span>100</span><span class=k>Target</span><span class=rd>None</span></div>'''
A = (P(0,T,25,52,"SPACE · RADAR",'<div class="radar stars space" style="position:absolute;inset:0"></div>',"","ALEPH 191,163")
   + P(0,T+52,25,B-T-52,"SHIP SYSTEMS",sysA,"","Kelasi · Nanoseer")
   + P(25,T,43,62,"MAIN",OUT)
   + P(25,T+62,43,B-T-62,"HELM",helm,"","click = send · hover = command")
   + P(68,T,32,46,"BEACON",BEACON,"","ship scan")
   + P(68,T+46,32,B-T-46,"CHAT",CHAT.replace('class=b','')) )
open("mock_a_helm_console.html","w").write(page("Space HUD A - Helm Console",A))

# ---------- Mock B: Tactical ----------
strip = f'''<div style="position:absolute;inset:.3em .7em;display:grid;grid-template-columns:2fr 2fr 2fr 1fr 1fr 1fr;gap:1em;align-items:center">
<div><span class=k>HULL</span><div class=bar style="margin:0"><i style="width:100%;background:#b07a1f"></i><span>4009/4009</span></div></div>
<div><span class=k>SHIELD</span><div class=bar style="margin:0"><i style="width:82%;background:#2672c9"></i><span>6970/8500</span></div></div>
<div><span class=k>CAP</span><div class=bar style="margin:0"><i style="width:64%;background:#8a3fc9"></i><span>64%</span></div></div>
<div style="font-size:var(--fs-l)"><span class=k style="font-size:var(--fs-s)">SPD </span><span class=gr>4</span></div>
<div style="font-size:var(--fs-l)"><span class=k style="font-size:var(--fs-s)">HDG </span><span class=cy>NE</span></div>
<div><span class="mode" style="border-color:var(--red);color:var(--red)">COMBAT</span></div></div>'''
tgt = f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:1em;height:100%">
<div><div style="font-size:var(--fs-l)" class=rd>✕ Pirate Corvette #4412</div><div class=k>dist 6 · bearing NE · hostile</div>
<div class=k style="margin-top:.4em">HULL</div><div class=bar><i style="width:47%;background:#c94a2a"></i><span>1880/4000</span></div>
<div class=k>SHIELD</div><div class=bar><i style="width:12%;background:#2672c9"></i><span>620/5000</span></div></div>
<div>{btns([("FIRE ALL","r","weapon fire"),("AUTOFIRE","r","on"),("COUNTER","y","measures"),("SHIELD","bl","side?"),("SCAN TGT","c","ship scan"),("REPAIR","g","auto")],2)}</div></div>'''
tabsB = '<div class=tabs style="padding:0 0 .4em"><div class=on>FLIGHT</div><div>MINING</div><div>COMBAT</div><div>UTILITY</div></div>'
B_ = ('<div class="p" style="left:0;top:4.2%;width:100%;height:5.2%">'+strip+'</div>'
   + P(0,9.4,36,58,"MAIN",OUT)
   + P(0,67.4,22,B-67.4,"CHAT",CHAT)
   + P(22,67.4,14,B-67.4,"CREW STATUS",CREW)
   + P(36,9.4,34,54,"TACTICAL RADAR",'<div class="radar stars space" style="position:absolute;inset:0"></div>',"","range 50")
   + P(36,63.4,34,B-63.4,"TARGET",tgt)
   + P(70,9.4,30,44,"HELM",f'<div style="position:absolute;inset:.5em;display:grid;grid-template-columns:3fr 1fr;gap:.6em"><div>{compass("ne")}</div><div>{btns(THROTTLE,1)}</div></div>')
   + P(70,53.4,30,B-53.4,"ACTIONS",f'{tabsB}<div style="height:86%">{btns(MANEUVER+UTIL,3)}</div>'))
open("mock_b_tactical.html","w").write(page("Space HUD B - Tactical",B_))

# ---------- Mock C: Command Dock (laptop friendly) ----------
dock = f'''<div style="position:absolute;inset:.5em;display:grid;grid-template-columns:16% 9% 1fr;gap:.8em">
<div>{compass("w")}</div><div>{btns(THROTTLE,1)}</div>
<div style="display:grid;grid-template-rows:repeat(3,1fr);gap:.4em">
 <div style="display:grid;grid-template-columns:8em 1fr;gap:.5em;align-items:center"><span class=pr>TRICKS</span>{btns(MANEUVER,6)}</div>
 <div style="display:grid;grid-template-columns:8em 1fr;gap:.5em;align-items:center"><span class=or>MINING</span>{btns(MINING+MINING2[:2],6)}</div>
 <div style="display:grid;grid-template-columns:8em 1fr;gap:.5em;align-items:center"><span class=rd>COMBAT/UTIL</span>{btns(COMBAT[:3]+[COMBAT[5],UTIL[0],UTIL[5]],6)}</div>
</div></div>'''
vit = f'''<div style="position:absolute;inset:.25em .7em;display:flex;gap:1.4em;align-items:center">
<span class=go>HULL 4009</span><span class=bl>SHLD 8500</span><span class=pr>CAP 100%</span><span class=gr>SPD 2</span><span class=cy>HDG W</span>
<span class=k>Aleph (191,163)</span><span class=or style="margin-left:auto">CARGO 142/400</span><span class=mode>MINING</span></div>'''
C = (P(0,T,72,61,"MAIN",OUT)
   + '<div class="p" style="left:0;top:65.2%;width:72%;height:4%">'+vit+'</div>'
   + P(0,69.2,72,B-69.2,"COMMAND DOCK",dock,"","nsui dock hide")
   + P(72,T,28,38,"RADAR",'<div class="radar stars space" style="position:absolute;inset:0"></div>')
   + P(72,T+38,28,26,"BEACON",BEACON)
   + P(72,T+64,28,B-T-64,"CHAT",CHAT))
open("mock_c_command_dock.html","w").write(page("Space HUD C - Command Dock",C))
print("built")
