import requests
import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk

entry_global = None
textbuffer_global = None

def sendPrompt(button):
    prompt = {
        "prompt": entry_global.get_text()
    }

    r = requests.post('http://127.0.0.1:8000/chat', json=prompt)
    print("RAW RESPONSE:", r.text)

    data_json = r.json()
    respuesta = data_json["response"]

    # Insertar el texto en el TextBuffer
    textbuffer_global.set_text(respuesta)

def on_activate(app):
    global entry_global
    global textbuffer_global

    win = Gtk.ApplicationWindow(application=app)
    win.set_title("Ejemplo GTK 4")
    win.set_default_size(500, 350)

    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8, margin_top=12)

    # Entrada del mensaje
    entry = Gtk.Entry()
    entry.set_placeholder_text("Escribe algo...")
    entry_global = entry

    #boton
    btn = Gtk.Button()
    btn.connect("clicked", sendPrompt)
    
    btn.set_margin_top(4)
    btn.set_margin_bottom(4)
    
    hbox = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=6)
    hbox.set_margin_start(10)
    hbox.set_margin_end(10)

    icon = Gtk.Image.new_from_icon_name("mail-send-symbolic")

    label = Gtk.Label(label="Enviar")
    label.set_hexpand(True)
    label.set_xalign(0.5)

    hbox.append(icon)
    hbox.append(label)

    btn.set_child(hbox)

    # --- TextView con scroll ---
    textview = Gtk.TextView()
    textview.set_wrap_mode(Gtk.WrapMode.WORD)
    textview.set_editable(False)
    textview.set_cursor_visible(False)

    textbuffer_global = textview.get_buffer()

    scroll = Gtk.ScrolledWindow()
    scroll.set_child(textview)

    # Activar scroll automático
    scroll.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)

    scroll.set_vexpand(True)
    scroll.set_hexpand(True)

    # Añadir widgets
    box.append(entry)
    box.append(btn)
    box.append(scroll)

    win.set_child(box)
    win.present()

app = Gtk.Application(application_id='silent.hanna.ia')
app.connect("activate", on_activate)
app.run(None)
