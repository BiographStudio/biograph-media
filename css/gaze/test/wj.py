import gi,sys
gi.require_version('Gtk','3.0');gi.require_version('WebKit2','4.1')
from gi.repository import Gtk,GLib,WebKit2 as W
v=W.WebView();win=Gtk.Window();win.set_default_size(390,760);win.add(v);win.show_all()
JS=open(sys.argv[2]).read()
def cb(o,r):
    try:print(v.call_async_javascript_function_finish(r).to_string())
    except Exception as e:print('ERR',e)
    Gtk.main_quit()
v.connect('load-changed',lambda w,e:e==W.LoadEvent.FINISHED and GLib.timeout_add(1500,lambda:(v.call_async_javascript_function(JS,-1,None,None,None,None,cb),False)[1]))
GLib.timeout_add(45000,Gtk.main_quit);v.load_uri(sys.argv[1]);Gtk.main()
