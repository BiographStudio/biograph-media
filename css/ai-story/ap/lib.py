def T(en,el): return f'<span class="en" lang="en">{en}</span><span class="el" lang="el">{el}</span>'
class Film:
    """Μία λήψη: κάθε στοιχείο παίρνει ένα διάστημα του scroll (σε svh) και το CSS το δείχνει μόνο εκεί."""
    def __init__(s): s.items=[];s.y=0.
    def at(s,a,b): return (a,b)
    def add(s,html,a,b,anim=None,extra=None): s.items.append((html,a,b,anim,extra))
    def out(s,id,cls=''):
        L=s.y;h=''
        for html,a,b,anim,extra in s.items:
            r=f'contain {a/L*100:.3f}% contain {min(b/L*100,100):.3f}%'
            if extra: r+=','+f'contain {extra[0]/L*100:.3f}% contain {min(extra[1]/L*100,100):.3f}%'
            h+=html.replace('@@',f'style="animation-range:{r}"')
        return f'<main id="{id}" class="{cls}"><section class="film" style="height:{L+100:.1f}svh"><div class="st">{h}</div></section></main>'
IC=lambda d:f'<svg class="ic" viewBox="0 0 48 48" aria-hidden="true">{d}</svg>'
I=dict(
wheat=IC('<path d="M24 44V14M24 14c-4-3-4-7 0-10 4 3 4 7 0 10M24 22c-6 0-8-3-8-7 5 0 8 2 8 7M24 22c6 0 8-3 8-7-5 0-8 2-8 7M24 30c-6 0-8-3-8-7 5 0 8 2 8 7M24 30c6 0 8-3 8-7-5 0-8 2-8 7"/>'),
cards=IC('<path d="M17 12h14a2 2 0 0 1 2 2v22a2 2 0 0 1-2 2H17a2 2 0 0 1-2-2V14a2 2 0 0 1 2-2zM15 16 9 18a2 2 0 0 0-1.200 2.500l5 15M33 16l6 2a2 2 0 0 1 1.200 2.500l-5 15M24 20l4 5-4 5-4-5z"/>'),
window=IC('<path d="M8 6h16v36H8zM16 6v36M8 18h16M8 30h16M24 12l16 8M24 22l16 8M24 32l16 8"/>'),
fork=IC('<path d="M18 5v14a6 6 0 0 0 12 0V5M24 25v18M11 9c-2 3-2 7 0 10M37 9c2 3 2 7 0 10"/>'),
wave=IC('<path d="M4 34c8 0 9-18 20-18 6 0 9 4 9 8 0 3-2 5-5 5-2 0-4-1-4-3M4 41c6 0 6-3 12-3s6 3 12 3 6-3 16-3M36 16l4-6 4 6"/>'),
face=IC('<path d="M14 6h20v36H14zM10 2h28v44H10zM24 15a5 6 0 1 1 0 12 5 6 0 0 1 0-12M17 38c0-5 3-8 7-8s7 3 7 8"/>'),
eye=IC('<path d="M4 24s7-12 20-12 20 12 20 12-7 12-20 12S4 24 4 24zM24 17a7 7 0 1 1 0 14 7 7 0 0 1 0-14"/>'),
rope=IC('<path d="M10 14v28M38 14v28M6 42h8M34 42h8M10 14c2 14 26 14 28 0M10 10a2 2 0 1 1 0 4 2 2 0 0 1 0-4M38 10a2 2 0 1 1 0 4 2 2 0 0 1 0-4"/>'),
door=IC('<path d="M12 44V6h24v38M6 44h36M30 25v2M12 6l12 5v33"/>'),
loupe=IC('<path d="M21 7a14 14 0 1 1 0 28 14 14 0 0 1 0-28M31 31l11 11M15 21h12M21 15v12"/>'),
label=IC('<path d="M8 13h32v22H8zM13 20h14M13 25h22M13 30h9"/>'),
tag=IC('<path d="M16 16 28 6h12v12L20 40 8 28zM34 11a1.800 1.800 0 1 1 0 3.600 1.800 1.800 0 0 1 0-3.600M18 26l6 6"/>'),
scissors=IC('<path d="M12 30a6 6 0 1 1 0 12 6 6 0 0 1 0-12M36 30a6 6 0 1 1 0 12 6 6 0 0 1 0-12M15.500 31 32 5M32.500 31 16 5"/>'),
tape=IC('<path d="M18 10a11 11 0 1 1 0 22 11 11 0 0 1 0-22M18 17a4 4 0 1 1 0 8 4 4 0 0 1 0-8M18 32h26v8H18c-7 0-11-5-11-11M24 32v4M30 32v4M36 32v4"/>'),
needle=IC('<path d="M40 6 16 34M40 6c1 3-1 6-4 7M37 9l-1 1M16 34c-4 5-10 6-10 2s8-4 14 0 8 8 14 6 4-8 0-8"/>'),
hanger=IC('<path d="M19 12a5 5 0 1 1 7 4.500c-1.500.700-2 1.500-2 3.500L43 34c1.500 1.200 1 4-1 4H6c-2 0-2.500-2.800-1-4l19-14"/>'),
button=IC('<path d="M24 6a18 18 0 1 1 0 36 18 18 0 0 1 0-36M24 11a13 13 0 1 1 0 26 13 13 0 0 1 0-26M20 19v.1M28 19v.1M20 28v.1M28 28v.1M20 19l8 9M28 19l-8 9"/>'),
)
def txt(ic,k,h,p=None,c=''):
    return f'<div class="t {c}" @@>'+(I[ic] if ic else '')+(f'<small>{T(*k)}</small>' if k else '')+f'<h2>{T(*h)}</h2>'+(f'<p>{T(*p)}</p>' if p else '')+'</div>'
