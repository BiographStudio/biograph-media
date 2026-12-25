o=open('../biograph-media/css/gaze/live/menu.txt').read()
import re
EL=re.search(r':is\((\.collection-[^)]*)\)',o)[1]
W='html body:not(#zz1):not(#zz2) .header .header-menu .header-menu-nav-wrapper'
I=W+' .header-menu-nav-item'
E=I.replace('html body:not(#zz1):not(#zz2)','html body:not(#zz1):not(#zz2):is('+EL+')')
en,el=':has(>a[href="/ai-productions"])',':has(>a[href="/el-ai-productions"])'
b=lambda s,x='':f'{s}{en}{x},{s}{el}{x}'
f='''font-family: 'Inter Tight',"Helvetica Neue",Helvetica,Arial,sans-serif'''
css=f'''
/* ΜΕΝΟΥ: AI PRODUCTIONS ΚΕΝΤΡΙΚΗ ΕΠΙΛΟΓΗ, 04 ΑΝΑΜΕΣΑ ΣΕ CAPABILITIES ΚΑΙ CONTACT (23 DEC 2026) */
{W}:has(a[href="/ai-productions"]) .header-menu-nav-item:nth-last-child(2) {{ grid-row-start: 3 !important; grid-row-end: 4 !important; align-self: start !important; margin-bottom: 79.84px !important; }}
{W}:has(a[href="/ai-productions"]) .header-menu-nav-item:nth-last-child(1) .header-menu-nav-item-content:before {{ counter-increment: bio 2; }}
{b(I)} {{ display: block !important; position: relative !important; z-index: 6; align-self: end !important; width: auto !important; margin: 0 !important; padding: 0 !important; grid-row-start: 3 !important; grid-row-end: 4 !important; grid-column-start: 1 !important; grid-column-end: 6 !important; }}
{I}{el} {{ display: none !important; }}
{E}{en} {{ display: none !important; }}
{E}{el} {{ display: block !important; }}
{b(I,' a')},{b(I,' a:hover')} {{ display: flex !important; align-items: flex-start; gap: 28px; padding: 6px 0 !important; {f} !important; font-size: 64px !important; line-height: 1.06 !important; font-weight: 300 !important; letter-spacing: -.025em !important; color: #ecebe7 !important; white-space: nowrap; }}
{b(I,' a:before')} {{ content: "04"; flex: none; {f}; font-weight: 400; font-size: 11px; letter-spacing: .2em; line-height: 1; padding-top: 14px; width: 22px; opacity: .55; }}
{b('.header--menu-open .header-menu-nav-item')} {{ transition-delay: .25s !important; }}
@media screen and (max-width: 767px) {{
{W}:has(a[href="/ai-productions"]) .header-menu-nav-item:nth-last-child(2) {{ margin-bottom: 58.64px !important; }}
{b(I,' a')},{b(I,' a:hover')} {{ font-size: 44px !important; gap: 20px; }}
{b(I,' a:before')} {{ padding-top: 9px; }}
}}
'''
open('menu5.txt','w').write(css.strip()+'\n')
