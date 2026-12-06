# Put this file next to project_theme.py and run: python contrast.py
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "project_theme.py"), encoding="utf-8").read()
start = src.index("THEMES = {"); end = src.index("def apply_project_theme")
ns = {}; exec(src[start:end], ns); T = ns["THEMES"]
def lum(h):
    h=h.lstrip("#"); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c: c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def cr(a,b):
    la,lb=lum(a),lum(b); hi,lo=max(la,lb),min(la,lb); return (hi+0.05)/(lo+0.05)
W="#FFFFFF"
rows=[("Main text on page background","text","bg",4.5),
("Main text on white surface","text","surface",4.5),
("Main text on sidebar","text","side",4.5),
("Muted/caption text on page background","muted","bg",4.5),
("Muted/caption text on sidebar","muted","side",4.5),
("Muted/caption text on white surface","muted","surface",4.5),
("Text in bot chat bubble","text","bot",4.5),
("Text in user chat bubble","text","user",4.5),
("Secondary button text on its fill","text","tint",4.5),
("Secondary button text on hover fill","text","tint_h",4.5),
("Heading text on banner gradient start","text","head1",4.5),
("Heading text on banner gradient end","text","head2",4.5),
("Link colour on page background","accent","bg",4.5),
("Button border vs page background (non-text)","control","bg",3.0),
("Focus outline vs page background (non-text)","focus","bg",3.0)]
for name,t in T.items():
    print("==",name)
    print(f"  PRIMARY BUTTON white on accent {t['accent']}: {cr(W,t['accent']):.2f}  hover {t['accent_h']}: {cr(W,t['accent_h']):.2f}")
    print(f"  Disabled chat send (white on muted): {cr(W,t['muted']):.2f}")
    for label,a,b,need in rows:
        r=cr(t[a],t[b]); print(f"  {'OK  ' if r>=need else 'FAIL'} {r:5.2f} (need {need})  {label}")
