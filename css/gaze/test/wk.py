import gi,sys,json,time
gi.require_version('Gtk','3.0');gi.require_version('WebKit2','4.1')
from gi.repository import Gtk,Gdk,GLib,WebKit2 as W
url=sys.argv[1];jobs=json.loads(sys.argv[2]) # [[expr start, total drag px (+ κάτω), frames], ...]
import os
v=W.WebView();s=v.get_settings();s.set_enable_smooth_scrolling(True)
win=Gtk.Window();win.set_default_size(int(sys.argv[3]) if len(sys.argv)>3 else 390,int(sys.argv[4]) if len(sys.argv)>4 else 700);win.add(v);win.show_all()
def js(c,cb):
    def f(o,r):
        try:cb(json.loads(v.evaluate_javascript_finish(r).to_string()))
        except Exception as e:print('ERR',e);cb(None)
    v.evaluate_javascript('JSON.stringify((()=>{'+c+'})())',-1,None,None,None,f)
def ev(dy,stop=False):
    e=Gdk.Event.new(Gdk.EventType.SCROLL);sc=e.scroll
    sc.window=v.get_window();sc.send_event=0;sc.time=int(time.monotonic()*1000)&0x7fffffff
    sc.x=190;sc.y=350;sc.x_root=190;sc.y_root=350;sc.direction=Gdk.ScrollDirection.SMOOTH;sc.delta_x=0;sc.delta_y=dy;sc.is_stop=stop
    e.set_device(Gdk.Display.get_default().get_default_seat().get_pointer())
    e.set_source_device(Gdk.Display.get_default().get_default_seat().get_pointer())
    Gtk.main_do_event(e)
INFO='const q=s=>{const e=document.querySelector(s).getBoundingClientRect();return [Math.round(e.top+scrollY),Math.round(e.bottom+scrollY)]};return {y:scrollY,vh:innerHeight,an:q(".anA"),gz:q(".gzo"),hands:q(".hands"),H:document.documentElement.scrollHeight,snap:getComputedStyle(document.documentElement).scrollSnapType}'
def run(i):
    if i>=len(jobs):Gtk.main_quit();return
    st,d,n=jobs[i]
    js(f'const vh=innerHeight/100,A=document.querySelector(".anA").getBoundingClientRect().top+scrollY,Z=document.querySelector(".gzo").getBoundingClientRect().top+scrollY;scrollTo(0,{st});return 1',lambda _:GLib.timeout_add(900,go))
    def go():
        js(INFO,lambda a:step(a,0));return False
    def step(a,k):
        if k<n:ev(d/n/UNIT);GLib.timeout_add(16,lambda:(step(a,k+1),False)[1])
        else:
            ev(0,True);GLib.timeout_add(2600,lambda:(js(INFO,lambda b:(print(json.dumps({'job':jobs[i],'from':round(a['y']),'snap0':a['snap'],'to':round(b['y']),'d_vh':round((b['y']-a['y'])/b['vh']*100,1),'snap1':b['snap'],'geo':[b['an'],b['hands'],b['gz'],b['H'],b['vh']] if i==0 else 0}),flush=True),run(i+1))),False)[1])
UNIT=float(sys.argv[5]) if len(sys.argv)>5 else 40
v.connect('load-changed',lambda w,e:e==W.LoadEvent.FINISHED and GLib.timeout_add(2500,lambda:(run(0),False)[1]))
v.connect('load-failed',lambda *a:print('fail',a[2:]))
v.load_uri(url);GLib.timeout_add(110000,Gtk.main_quit);Gtk.main()
