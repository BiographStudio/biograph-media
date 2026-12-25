import gi,sys,subprocess,os,resource
gi.require_version('Gtk','3.0');gi.require_version('WebKit2','4.1')
from gi.repository import Gtk,GLib,WebKit2 as W
url,tag,sel=sys.argv[1:4];S=eval(sys.argv[4])
v=W.WebView();win=Gtk.Window();win.set_default_size(390,760);win.add(v);win.show_all();n=[0]
ev=[];t=2500
for s,ts in S:
    ev.append((t,'go',s));ev+=[(t+x,'shot',s) for x in ts];t+=max(ts)+100
def rss():
    o=subprocess.run(['ps','-eo','rss,comm'],capture_output=True,text=True).stdout;return max([int(l.split()[0])//1024 for l in o.splitlines()[1:] if 'WebKitWeb' in l]+[0])
def do(k,s):
    if k=='go': v.evaluate_javascript(f'scrollTo(0,document.querySelectorAll("{sel}")[{s}].getBoundingClientRect().top+scrollY)',-1,None,None,None,None)
    else:
        subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','x11grab','-video_size','390x760','-i',os.environ['DISPLAY'],'-frames:v','1',f'q/{tag}{n[0]:02d}.png']);print(s,rss(),end=' | ',flush=True);n[0]+=1
    return False
v.connect('load-changed',lambda w,e:e==W.LoadEvent.FINISHED and [GLib.timeout_add(a,do,k,s) for a,k,s in ev])
GLib.timeout_add(t+3500,Gtk.main_quit);v.load_uri(url);Gtk.main()
