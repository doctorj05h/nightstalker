// starfield + radar helpers (purely for the mock)
function stars(el,n){for(let i=0;i<n;i++){const s=document.createElement('i');s.style.cssText=`position:absolute;left:${Math.random()*100}%;top:${Math.random()*100}%;width:2px;height:2px;background:#fff;opacity:${.3+Math.random()*.7}`;el.appendChild(s)}}
function mark(el,x,y,ch,col,lbl){const s=document.createElement('div');s.style.cssText=`position:absolute;left:${x}%;top:${y}%;transform:translate(-50%,-50%);color:${col};font-weight:bold;font-size:var(--fs);text-align:center;line-height:1`;s.innerHTML=ch+(lbl?`<div style="font-size:var(--fs-s);font-weight:normal;opacity:.8;white-space:nowrap">${lbl}</div>`:'');el.appendChild(s)}
function radar(el){el.innerHTML+=`<svg viewBox="0 0 100 100" preserveAspectRatio="xMidYMid meet" style="position:absolute;inset:0;width:100%;height:100%">
<g fill="none" stroke="#1f6d6d" stroke-width=".3"><circle cx=50 cy=50 r=46/><circle cx=50 cy=50 r=32/><circle cx=50 cy=50 r=16/>
<line x1=50 y1=2 x2=50 y2=98 /><line x1=2 y1=50 x2=98 y2=50 /><line x1=17 y1=17 x2=83 y2=83 opacity=.4 /><line x1=83 y1=17 x2=17 y2=83 opacity=.4 /></g>
<path d="M50 50 L50 4 A46 46 0 0 1 82.5 17.5 Z" fill="#36d6d6" opacity=".08"/>
<g fill="#36d6d6" font-size="3" font-family="monospace" text-anchor="middle"><text x=50 y=1.8>N</text><text x=50 y=99.8>S</text><text x=1.5 y=51>W</text><text x=98.5 y=51>E</text></g>
<polygon points="50,46 53,53 50,51.5 47,53" fill="#3ee08a"/></svg>`}
