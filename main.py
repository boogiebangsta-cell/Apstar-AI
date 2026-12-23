
# ============================================================
# Apstar AI.py - OPENAI + GROQ ALLEBEI + ECHTE LOGO FOTO - PY ONLY
# OpenAI key haal je op platform.openai.com -> API keys (begint met sk-)
# LOGO FILE: ApstarAI747_logo.jpg moet naast deze .py staan
# JA bro - checkpoint MOET verbonden zijn met OpenAI
#
# Zo werkt het:
# - CHECKPOINT = je training / geheugen / persoonlijkheid
#   (je .txt / .json file met wat Apstar AI weet over drone games,
#    Bergen op Zoom, 747 games, villa, etc)
# - OPENAI = de hersenen / de motor die praat
#   (OpenAI API key, model gpt-4o-mini)
#
# Alleen checkpoint = Apstar AI weet dingen maar kan niet praten
# Alleen OpenAI = Apstar AI praat maar is gewoon een algemene AI, niet jouw Apstar AI
# Checkpoint + OpenAI SAMEN = jouw Apstar AI die praat zoals jij hem getraind hebt
#
# HOE VERBINDEN IN DEZE APP:
# 1. Instellingen -> OpenAI key plakken -> Opslaan
# 2. Instellingen -> Apstar AI Checkpoint - connect -> kies je checkpoint file
#    (bijv. Training_ApstarAI747 / checkpoint.txt / Apstar AI.json)
# 3. Test OpenAI Key -> moet YES zeggen
# 4. Ga naar Chat -> Apstar AI praat nu MET je checkpoint erbij
# ============================================================
# LOG UIT bro: geen rood INFO venster meer bij opstarten
import os as _os
_os.environ['KIVY_NO_CONSOLELOG'] = '1'
from kivy.config import Config as _Cfg
_Cfg.set('kivy', 'log_enable', '0')
_Cfg.set('kivy', 'log_level', 'critical')
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition, SlideTransition
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.uix.filechooser import FileChooserListView
from kivy.uix.image import Image
from kivy.graphics import Color, Line, RoundedRectangle, Ellipse, Rectangle
from kivy.core.window import Window
from kivy.core.clipboard import Clipboard
from kivy.metrics import dp
from kivy.clock import Clock
from kivy.animation import Animation
import os, json, threading, urllib.request, urllib.error


# ============================================================
# ECHT BOUWEN - ALS JE ZEGT "TEKEN EEN LIMOUSINE"
# dan tekent Apstar AI hem in Grafisch Tekenen EN maakt hij een .py bestand
# Bestand komt in: /storage/emulated/0/Download/limousine.py
# Open die .py en hij tekent de limousine opnieuw met turtle
# ============================================================
def maak_teken_py(wat):
    """Maakt een .py bestand dat 'wat' tekent met turtle"""
    wat = wat.lower().strip()
    if 'limo' in wat:
        naam = 'limousine'
        turtle_code = """# Limousine - gemaakt door Apstar AI
import turtle
t = turtle.Turtle()
t.speed(3)
t.pensize(4)
t.color('lime', 'black')
# Body van limousine - lang!
t.penup(); t.goto(-280, 0); t.pendown()
t.forward(560); t.right(90); t.forward(60); t.right(90); t.forward(560); t.right(90); t.forward(60)
# Dak
t.penup(); t.goto(-200, 60); t.pendown()
t.goto(-160, 110); t.goto(180, 110); t.goto(220, 60)
# Ramen
t.penup(); t.goto(-140, 70); t.pendown()
for x in [-140, -60, 20, 100]:
    t.penup(); t.goto(x, 70); t.pendown()
    t.goto(x+50, 70); t.goto(x+50, 100); t.goto(x, 100); t.goto(x, 70)
# Wielen
for x in [-180, 180]:
    t.penup(); t.goto(x, -10); t.pendown()
    t.circle(35)
    t.penup(); t.goto(x, 5); t.pendown()
    t.dot(15, 'lime')
t.hideturtle()
turtle.done()
print('Apstar AI heeft een limousine getekend!')
"""
    elif 'drone' in wat:
        naam = 'drone'
        turtle_code = """# Drone - gemaakt door Apstar AI
import turtle
t = turtle.Turtle()
t.speed(3); t.pensize(4); t.color('lime', 'black')
t.penup(); t.goto(-50, 0); t.pendown()
t.goto(50, 0); t.goto(50, 30); t.goto(-50, 30); t.goto(-50, 0)
for x,y in [(-80,20),(80,20),(-80,-20),(80,-20)]:
    t.penup(); t.goto(x,y); t.pendown(); t.circle(20)
t.hideturtle(); turtle.done()
print('Apstar AI heeft een drone getekend!')
"""
    elif 'huis' in wat or 'villa' in wat:
        naam = 'huis'
        turtle_code = """# Huis / Villa - gemaakt door Apstar AI
import turtle
t = turtle.Turtle()
t.speed(3); t.pensize(4); t.color('lime', 'black')
t.penup(); t.goto(-150, -100); t.pendown()
for _ in range(4):
    t.forward(300); t.left(90)
t.penup(); t.goto(-150, 200); t.pendown()
t.goto(0, 320); t.goto(150, 200)
t.hideturtle(); turtle.done()
print('Apstar AI heeft een huis getekend!')
"""
    elif 'auto' in wat or 'car' in wat:
        naam = 'auto'
        turtle_code = """# Auto - gemaakt door Apstar AI
import turtle
t = turtle.Turtle()
t.speed(3); t.pensize(4); t.color('lime', 'black')
t.penup(); t.goto(-150, 0); t.pendown()
t.forward(300); t.right(90); t.forward(50); t.right(90); t.forward(300); t.right(90); t.forward(50)
t.penup(); t.goto(-90, 50); t.pendown()
t.goto(-50, 100); t.goto(80, 100); t.goto(120, 50)
for x in [-90, 90]:
    t.penup(); t.goto(x, -10); t.pendown(); t.circle(30)
t.hideturtle(); turtle.done()
print('Apstar AI heeft een auto getekend!')
"""
    elif 'dier' in wat or 'hond' in wat or 'kat' in wat or 'dog' in wat or 'cat' in wat:
        naam = 'dier'
        turtle_code = """# Dier - gemaakt door Apstar AI
import turtle
t = turtle.Turtle()
t.speed(3); t.pensize(4); t.color('lime', 'black')
t.penup(); t.goto(-80, 0); t.pendown(); t.circle(80)
t.penup(); t.goto(-110, 100); t.pendown(); t.goto(-80, 160); t.goto(-50, 100)
t.penup(); t.goto(50, 100); t.pendown(); t.goto(80, 160); t.goto(110, 100)
t.penup(); t.goto(-30, 20); t.pendown(); t.dot(12, 'lime')
t.penup(); t.goto(30, 20); t.pendown(); t.dot(12, 'lime')
t.hideturtle(); turtle.done()
print('Apstar AI heeft een dier getekend!')
"""
    else:
        naam = wat.replace(' ', '_')[:20] or 'tekening'
        turtle_code = f"""# {wat} - gemaakt door Apstar AI
import turtle
t = turtle.Turtle()
t.speed(3); t.pensize(4); t.color('lime', 'black')
# Apstar AI tekening voor: {wat}
for i in range(4):
    t.forward(200); t.left(90)
t.penup(); t.goto(-50, 50); t.pendown()
t.circle(50)
t.hideturtle(); turtle.done()
print('Apstar AI heeft {wat} getekend!')
"""
    # Probeer op te slaan in Download, anders naast de app
    for pad in ['/storage/emulated/0/Download/', './', '/storage/emulated/0/']:
        try:
            vol = pad + naam + '.py'
            with open(vol, 'w', encoding='utf-8') as f2:
                f2.write(turtle_code)
            return vol, turtle_code
        except:
            continue
    return naam + '.py', turtle_code


NEON = (0.09, 0.65, 0.29, 1)
NEON_GLOW = (0.09, 0.65, 0.29, 0.30)
LICHT = (0.09, 0.65, 0.29, 1)  # alle tekst groen bro
WIT = (0.09, 0.65, 0.29, 1)  # tekst groen bro, was wit
ZWART = (1, 1, 1, 1)  # achtergrond wit bro
Window.clearcolor = (1, 1, 1, 1)

# ---------- OPENAI + GROQ + CHECKPOINT SAMEN ----------
# Allebei kan bro: kies in Instellingen OpenAI, Groq of ALLEBEI.
# ALLEBEI = eerst OpenAI, lukt dat niet dan automatisch Groq (en andersom als je maar 1 key hebt)
AI_PROVIDERS = {
    'openai': {'naam':'OpenAI','prefix':'sk-','url':'https://api.openai.com/v1/chat/completions','modellen':['gpt-4o-mini','gpt-4.1-mini','gpt-4o'],'site':'platform.openai.com'},
    'groq': {'naam':'Groq','prefix':'gsk_','url':'https://api.groq.com/openai/v1/chat/completions','modellen':['llama-3.3-70b-versatile','llama-3.1-8b-instant','openai/gpt-oss-20b'],'site':'console.groq.com'},
    'meta': {'naam':'Meta AI','prefix':'LLM_','url':'https://api.meta.ai/v1/chat/completions','modellen':['muse-spark-1.3'],'site':'dev.meta.ai'},
}

_ckpt_cache = {}
def zoek_in_checkpoint(tekst, vraag, max_tekens=6000):
    """Zoek relevante stukjes in de hele checkpoint (ook 48MB), niet alleen het begin."""
    if not tekst or len(tekst.strip()) <= 10:
        return ""
    if len(tekst) <= max_tekens:
        return tekst
    stop = {"de","het","een","en","van","ik","je","jij","hij","zij","wij","wat","hoe","waar","wanneer","waarom","is","zijn","was","met","voor","op","in","aan","bij","naar","uit","over","als","dan","maar","ook","nog","wel","niet","geen","dit","dat","die","deze","kan","kun","wil","moet","heb","heeft","bro","Apstar AI","Apstar AI","vertel","zeg","maak","doe"}
    import re as _re
    woorden = []
    for w in _re.findall(r"[a-z0-9]{3,}", (vraag or "").lower()):
        if w not in stop and w not in woorden:
            woorden.append(w)
    if not woorden:
        return tekst[:max_tekens]
    sleutel = id(tekst)
    laag = _ckpt_cache.get(sleutel)
    if laag is None or len(laag) != len(tekst):
        _ckpt_cache.clear()
        laag = tekst.lower()
        _ckpt_cache[sleutel] = laag
    posities = []
    for w in woorden:
        start = 0; aantal = 0
        while aantal < 120:
            p = laag.find(w, start)
            if p < 0: break
            posities.append(p); start = p + len(w); aantal += 1
    if not posities:
        return tekst[:max_tekens]
    kandidaten = []
    gezien = set()
    for p in posities:
        begin = max(0, p - 450); blok_id = begin // 450
        if blok_id in gezien: continue
        gezien.add(blok_id)
        stuk_laag = laag[begin:begin+1100]
        score = sum(stuk_laag.count(w) * (2 if len(w) > 5 else 1) for w in woorden)
        kandidaten.append((score, begin))
    kandidaten.sort(reverse=True)
    gekozen = []; totaal = 0
    for score, begin in kandidaten:
        if any(abs(begin - b) < 900 for b, _ in gekozen): continue
        stuk = tekst[begin:begin+1100].strip()
        gekozen.append((begin, stuk)); totaal += len(stuk)
        if len(gekozen) >= 5 or totaal >= max_tekens: break
    gekozen.sort()
    return "\n---\n".join(s for _, s in gekozen)[:max_tekens]

def ai_chat_met_checkpoint(provider, key, vraag, checkpoint_tekst):
    cfg = AI_PROVIDERS[provider]; naam = cfg['naam']
    key = (key or '').strip().replace('\n','').replace(' ','')
    if not key:
        return f"FOUT: geen {naam} key. Ga naar Instellingen en plak je key."
    if not key.startswith(cfg['prefix']):
        return f"FOUT: {naam} key moet met {cfg['prefix']} beginnen bro."
    # Checkpoint tekst wordt het geheugen van Apstar AI
    if checkpoint_tekst and len(checkpoint_tekst.strip()) > 10:
        system = f"Je bent Apstar AI, een bro die helpt met bouwen. Praat als bro, kort, direct, in Nederlands.\n\nDIT IS JE TRAINING / CHECKPOINT, gebruik dit als je geheugen:\n{zoek_in_checkpoint(checkpoint_tekst, vraag)}\n\nAntwoord altijd als Apstar AI, met die training erbij."
        geheugen_aan = True
    else:
        system = "Je bent Apstar AI, een bro die helpt met bouwen. Praat als bro, kort, direct, in Nederlands."
        geheugen_aan = False
    laatste_fout = "onbekend"
    for model in cfg['modellen']:
        try:
            data = {
                "model": model,
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": vraag}
                ],
                "temperature": 0.7,
                "max_tokens": 1500 if provider == 'meta' else 300
            }
            req = urllib.request.Request(
                cfg['url'],
                data=json.dumps(data).encode('utf-8'),
                headers={
                    "Authorization": f"Bearer {key}",
                    "Content-Type": "application/json",
                    "User-Agent": "Mozilla/5.0 (Linux; Android 10; SM-A405FN) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
                    "Accept": "application/json",
                    "Accept-Language": "nl-NL,nl;q=0.9,en;q=0.8",
                    "Origin": "https://" + cfg['site'],
                    "Referer": "https://" + cfg['site'] + "/"
                }
            )
            with urllib.request.urlopen(req, timeout=20) as r:
                res = json.loads(r.read().decode('utf-8'))
                ant = res['choices'][0]['message']['content'].strip()
                if not geheugen_aan:
                    ant = ant + f"\n\n[ {naam} werkt wel, alleen checkpoint nog niet verbonden - ga naar Instellingen > Checkpoint ]"
                return ant
        except urllib.error.HTTPError as e:
            body = e.read().decode('utf-8', errors='ignore')
            laatste_fout = f"{e.code} {body[:150]}"
            if e.code == 403:
                return f"FOUT 403: {naam} blokkeert dit verzoek. Check je key / tegoed op {cfg['site']}"
            if e.code == 401:
                return f"FOUT 401: je {naam} key is fout of verlopen. Maak een nieuwe op {cfg['site']}"
            if e.code == 404:
                continue
            if e.code == 429:
                return f"FOUT 429: {naam} te veel vragen of geen tegoed bro. Wacht 1 minuut of check {cfg['site']}"
            return f"FOUT {e.code}: {body[:200]}"
        except Exception as e:
            return f"FOUT internet: {str(e)[:200]}. Check of je wifi aan staat."
    return f"FOUT: geen model werkt - {naam} zegt: " + str(laatste_fout) + " - probeer over 1 minuut weer of maak een nieuwe key"

def openai_chat_met_checkpoint(key, vraag, checkpoint_tekst):
    return ai_chat_met_checkpoint('openai', key, vraag, checkpoint_tekst)
def groq_chat_met_checkpoint(key, vraag, checkpoint_tekst):
    return ai_chat_met_checkpoint('groq', key, vraag, checkpoint_tekst)
def meta_chat_met_checkpoint(key, vraag, checkpoint_tekst):
    return ai_chat_met_checkpoint('meta', key, vraag, checkpoint_tekst)
def heeft_ai_key(app):
    return bool((getattr(app,'openai_key','') or '').startswith('sk-') or (getattr(app,'groq_key','') or '').startswith('gsk_') or (getattr(app,'meta_key','') or '').startswith('LLM_'))
def ApstarAI_chat(app, vraag, checkpoint_tekst):
    """Praat via de gekozen AI. 'beide' = OpenAI eerst, Groq als backup."""
    keuze = getattr(app, 'ai_keuze', 'beide')
    volgorde = ['openai','groq','meta'] if keuze == 'beide' else [keuze]
    laatste = 'FOUT: geen key. Ga naar Instellingen en plak je OpenAI (sk-), Groq (gsk_) of Meta AI (LLM_) key.'
    for provider in volgorde:
        key = getattr(app, provider + '_key', '') or ''
        if not key.startswith(AI_PROVIDERS[provider]['prefix']):
            continue
        ant = ai_chat_met_checkpoint(provider, key, vraag, checkpoint_tekst)
        if not ant.startswith('FOUT'):
            app.laatste_ai = AI_PROVIDERS[provider]['naam']
            return ant
        laatste = ant
        if keuze != 'beide':
            return ant
    # gekozen AI heeft geen key? pak de andere als die er wel is
    if keuze != 'beide':
        for andere in ['openai','groq','meta']:
            if andere == keuze: continue
            key = getattr(app, andere + '_key', '') or ''
            if key.startswith(AI_PROVIDERS[andere]['prefix']):
                return ai_chat_met_checkpoint(andere, key, vraag, checkpoint_tekst)
    return laatste

def ApstarAI_analyseer_foto(app, pad, vraag=''):
    """Echte foto analyse met Groq/OpenAI vision. Geen verzonnen tekst meer."""
    import base64, mimetypes
    try:
        mime=mimetypes.guess_type(pad)[0] or 'image/jpeg'
        b64=base64.b64encode(open(pad,'rb').read()).decode()
    except Exception as e:
        return f'FOUT foto lezen: {e}'
    prompt=(vraag.strip() or 'Analyseer deze screenshot/foto.')+"""
Antwoord als Apstar AI, kort en simpel Nederlands, als bro.
Zeg alleen wat je ECHT ziet op de foto. Verzin niks. Geen plaats, game of tekst verzinnen als het er niet staat.
1) Wat zie je precies (lees tekst op knoppen/scherm letterlijk)
2) Wat is de fout of het probleem, als er een fout is
3) Wat moet Muhammad nu doen, stap voor stap
Als je iets niet kan lezen, zeg: dat kan ik niet lezen."""
    pogingen=[('groq','meta-llama/llama-4-scout-17b-16e-instruct'),('openai','gpt-4o-mini')]
    laatste='FOUT: geen Groq (gsk_) of OpenAI (sk-) key. Ga naar Instellingen en plak je key.'
    for provider,model in pogingen:
        key=getattr(app,provider+'_key','') or ''
        if not key.startswith(AI_PROVIDERS[provider]['prefix']): continue
        data={"model":model,"messages":[{"role":"user","content":[{"type":"text","text":prompt},{"type":"image_url","image_url":{"url":f"data:{mime};base64,{b64}"}}]}],"temperature":0.2,"max_tokens":900}
        req=urllib.request.Request(AI_PROVIDERS[provider]['url'],data=json.dumps(data).encode(),headers={"Authorization":f"Bearer {key}","Content-Type":"application/json"})
        try:
            with urllib.request.urlopen(req,timeout=60) as r:
                return json.loads(r.read().decode())['choices'][0]['message']['content'].strip()
        except Exception as e:
            laatste=f'FOUT {AI_PROVIDERS[provider]["naam"]} foto analyse: {str(e)[:180]}'
    return laatste

def sla_widget_jpeg_op(widget, naam='tekening'):
    # Sla de tekening op als echte .jpg in Download - ook ZONDER Pillow bro
    import time
    schoon = ''.join(c if c.isalnum() else '_' for c in (naam or 'tekening').lower())[:30] or 'tekening'
    bestandsnaam = f'ApstarAI747_{schoon}_{int(time.time())}.jpg'
    # Eigen map EERST bro: Download/Pictures blokkeert Android vaak
    eigen = ''
    try:
        eigen = os.path.dirname(os.path.abspath(__file__)) + '/'
    except Exception:
        pass
    mappen = [eigen, '/storage/emulated/0/Download/Meta AI/Apstar AI/', '/storage/emulated/0/Download/', '/storage/emulated/0/Pictures/', './']
    mappen = [m for m in mappen if m]
    for m in mappen:
        try: os.makedirs(m, exist_ok=True)
        except Exception: pass
    # 1) Probeer met Pillow als hij er is
    try:
        from PIL import Image as PILImage
        tmp_png = (eigen or './') + '_ApstarAI_tmp.png'
        widget.export_to_png(tmp_png)
        img = PILImage.open(tmp_png).convert('RGB')
        for map_pad in mappen:
            try:
                vol = map_pad + bestandsnaam
                img.save(vol, 'JPEG', quality=92)
                return vol, None
            except Exception:
                continue
    except Exception:
        pass
    laatste_fout = 'onbekend'
    # 2) Zonder Pillow: Kivy/SDL slaat zelf jpg op als de naam op .jpg eindigt
    for map_pad in mappen:
        try:
            vol = map_pad + bestandsnaam
            widget.export_to_png(vol)
            with open(vol, 'rb') as f:
                kop = f.read(3)
            if kop[:2] == b'\xff\xd8':
                return vol, None
            # Toch png geworden? Hernoem eerlijk naar .png
            png_vol = vol[:-4] + '.png'
            os.rename(vol, png_vol)
            return png_vol, None
        except Exception as e:
            laatste_fout = e
            continue
    return None, 'Opslaan lukte niet bro: ' + str(laatste_fout)

class NeonBox(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(pos=self.teken, size=self.teken)
        Clock.schedule_once(self.teken, 0.02)
    def teken(self, *a):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(*ZWART)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(18)])
            Color(*NEON_GLOW)
            Line(rounded_rectangle=(self.x-dp(2), self.y-dp(2), self.width+dp(4), self.height+dp(4), dp(20)), width=dp(3))
            Color(*NEON)
            Line(rounded_rectangle=(self.x, self.y, self.width, self.height, dp(18)), width=dp(2))

class NeonKnop(Button):
    def __init__(self, tekst, klik=None, hoogte=dp(60), grootte=dp(15), **kw):
        super().__init__(**kw)
        self.text = tekst
        self.font_size = grootte
        self.bold = True
        self.color = LICHT
        self.background_normal = ''
        self.background_color = (1, 1, 1, 1)
        self.size_hint = (1, None)
        self.height = hoogte
        self.halign = 'center'
        self.valign = 'middle'
        self.text_size = (self.width - dp(20), None)
        self.bind(width=self._tekst, pos=self.teken, size=self.teken)
        Clock.schedule_once(self.teken, 0.02)
        if klik:
            self.bind(on_release=lambda x: klik())
    def _tekst(self, *a):
        self.text_size = (self.width - dp(20), None)
    def teken(self, *a):
        self.canvas.before.clear()
        with self.canvas.before:
            Color(*ZWART)
            RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(16)])
            Color(*NEON_GLOW)
            Line(rounded_rectangle=(self.x-dp(2), self.y-dp(2), self.width+dp(4), self.height+dp(4), dp(18)), width=dp(3))
            Color(*NEON)
            Line(rounded_rectangle=(self.x, self.y, self.width, self.height, dp(16)), width=dp(2))

LOGO_B64="""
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
"""
STERREN_B64="""
/9j/4AAQSkZJRgABAQAAAQABAAD/2wBDAAUDBAQEAwUEBAQFBQUGBwwIBwcHBw8LCwkMEQ8SEhEPERETFhwXExQaFRERGCEYGh0d
Hx8fExciJCIeJBweHx7/2wBDAQUFBQcGBw4ICA4eFBEUHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4eHh4e
Hh4eHh4eHh7/wAARCAeABDgDASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUF
BAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVW
V1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi
4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAEC
AxEEBSExBhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVm
Z2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq
8vP09fb3+Pn6/9oADAMBAAIRAxEAPwD7LooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooo
oAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKK
KKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKAC
iiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACq97e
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
Dgg9RXprKrDDKD9RVaTTtPkffJY2zN6mIE/ypToJ7A4X2Oe0BDLeRYB4OT+FdXUcMEMIxDFHGP8AZUCpKulT5FYcY8qCiiitCgoo
ooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAK
KKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKA
CiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiii
gAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAoo
ooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAK
KKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKA
CiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiii
gAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooqjrt6LHTpJQfnb5U+p70m7K7E3YqanrkdvM0ECh3X7zHoD6V
Z0nUkvRtICyAZx61wvmHfk55rS0yZoZVkU4KnNcP1iSld7GCqO53FFMgkWWJZF6MM0+u9O50BRRRQAUUUUAFFFFABRRRQAUkjrGj
O7BVUZJPalrn/GN95cKWaH5n+Z8enpUzlyq4pOyuLP4hHnYhjBjBxluprYsbqO7gEiceo9K89ic7sc10Hh+68i4UMfkfg1x068ub
3tjCFR31OpoooruOgKKKKACiiigAooooAKKKKACoL+7is7czTHAHQdyanri/FV99pvzEhJjh+Ue57ms6s+SNyZy5UasPiAtPh4gI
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
lQiyXBMoaHbSW9sTKu13Ocegq/RRWkYqKsikrKwUUUVQwooooAKKKKAOE1rSbuHUpTFbTSROxZWRCwx+FOstIv52C/ZpIh3aRSoH
513NFYOhFsj2aM7StJt7FQwQSTd5G6/h6VNqNnb3sPlXNv5g7HuPoat0VqopKxVlscBqWiXlnOTbQXFxCTwRHlh9QP51Pp1neuVH
2Sdf96Mj+ddxRWTw8WS6aZFZxGG2jiPVRz9aloorZKysWFFFFMAooooAKg1CD7TZTW/99CB9anooauB50dM1CKZozZXBwcZEZI/A
1qadoV3cMDMjQR99w+Y/hXY0VgsPG5n7NFaxs4LOLy7eEL6nufqapa3pNrqEZZ4GSbHEsYGfx9a1qK1cU1Yuy2POpNM1K1nMZs7i
ROzpGSCP6Vs6PY3UkyeZBJGmRkupXj8a6yisvq8bk+zQUUUVuWFFFFABRRRQAVkeKrGS+04CFS0kbbgB1I71r0UpLmVmJq553b6f
f5wbG5z7xNW7pXh93IlvgVXtGDyfqe1dPRWSoRTuSqaRHFGkUQjjiVEHRVGBXP6/oEFwDNaQtDP1IVco34dvwrpKK0lFSVmU0med
W9lqMcmySwugQcZ8okfnRXotFYvDxfUj2aCiiiug0CiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA
KKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKK
ACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACii
igAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAo
oooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA
KKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKK
ACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACii
igAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACub1rW2Fw1tavtC8Mw6k+1auu3osdOeUNiRvlT6
muCLMTuzmubETaVkZVJW0R1WiavIZBFcPuU9yeRXRVwFmSpBrs9IuPtFmpJyy8Gpw1Rv3WKlJvRlyiiius2CiiigAooooAKKKKAC
iiigBs0iRRNLI21FGSa5O81y4uJiYnMcYPygcH8au+Mr4RwJZIwDSfM/07Vyqlt3PeuPEVHsjCrJ7I7bQtSN0vlSkeYOh9a1a4nT
ZWhlR1OCpzXZwyLLEsi9GGa0w9RyVnuXTldWY+iiiug0CiiigAooooAKKKKACiiigCpqt9HYWhmfknhV9TXMrrN484lMx+g6flTP
FV/9p1AwxsDHDlR7nvWXBu347iuGvUbehz1JNvQ77TLtby3DjAYfeFWq5fQLnyLgAnCPw1dRXTRqc8ddzWEuZBRRRWpYUUUUAFFF
FABRRRQAUUUyaRIYnlkOEQEk+1AGX4g1YWIEMRHnMM5P8IrJsNYuUnzJIXUnkMax9QunvbyWckEscgeg7UtqTkGvPqVZOV0zmlNt
3R6DDIk0SyIcqwyKfWN4cucobdj7rWzXbTnzxubxd1cKKKKsoKKKKACiiigAooooAKKKoa7eix055Q2JG+VPqaTdldibsZWta2wu
GtrV9oXhmHUn2p2iavIZBFcPuU9yeRXKlmJ3ZzV2zJUg157qy5uY5ud3ud/RVPSLj7RZqScsvBq5XoRkpK6OlO6uFFFFMYUUUUAF
FFFABRRRQAU2aRIomlkbaijJNOrnvGV8I4EskYBpPmf6dqmcuVXFJ2Vylea5cXExMTmOMH5QOD+NbOhakbpfKlI8wdD61xKlt3Pe
tXTZWhlR1OCpzXBGrKM7tnNGbUrs7aimQyLLEsi9GGafXo7nUFFFFABRRRQAUUUUAFFFFABVTVb6OwtDM/JPCr6mrdcX4qv/ALTq
BhjYGOHKj3Pes6s+WJM5WQ9dZvHnEpmP0HT8q6fTLtby3DjAYfeFcDBu347iug0C58i4AJwj8NXHSquMtdjCE2nqdRRRRXoHSFFF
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
cBxwfQ+tcsnhbUFc/vbbGeDub/CuxoqJU4y3JcU9zE0zQIrdhLcss0g6DHyj/GtrB9f0paKcYqKshpJbFLU7FL+3MMyRSL23A5B9
QR0rmv8AhFdRimJintnjzxuZgf5V2VFKVOMtwcUzG0fSJbWVZbiRGK9ApJFbNFFOMFFWQJJbBRRRVDCiiigAooooAKKKKACiiigA
ooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAoooo
AKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKK
KACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACi
iigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKbJIka7pHVB6k4pVZWUMrBgehB
ouAtFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFMeWJGCvIisegJxT6LgFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFMWaJpDGJELj
qoPNPouAUUUUAFFFFABRRRQAUUUUAFFFFABRRQSACSQAO5oAKKZHLHKCY5FcD0OafQAUUUUAFFFFABRRRQAUUUUAFFFFABRRTZJE
jXdI6oPUnFADqKRWVlDKwYHoQaWgAooooAKKKKACiiigAooooAKKKKACiimPLEjBXkRWPQE4ovYB9FFFABRRRQAUUUUAFFFFABRR
RQAUUUUAFFFMWaJpDGJELjqoPNFwH0UUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUEgAkkADuaZHLHKCY5FcD0OaLgPooooAKKKKAC
iiigAooooAKKKKACiiigAopskiRrukdUHqTilVlZQysGB6EGi4C0UUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUx5YkYK8iKx6AnFP
ouAUUUUAFFFFABRRRQAUUUUAFMmkSGF5XOFQEmn1z3jK+8uBLKM/NJ8z4PQdqmcuVXFJ2VzGv9TmvLlpHJC/wrngCtLw/qDRSiN2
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
UUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUU
AFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFF
FABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABR
RRQAUUUUAFFFV729t7RQZnAJ6KOppNpK7BuxYoqtZX1vdj903I6qetWaE01dCTuFFFFMYUUUUAFFFFABRRRQAUUUUAFFFUrzVLS2
k8t33OOoXnFKUlFXYm0ty7RUdvPFcRiSJgy1JQnfVDCiiimAUUUUAFFFFABRRRQAUUUUAFFBIAJJAA6k1nnWLLzvLDk/7QHFTKSj
uxNpbmhRSKwZQykEHoRS1QwooooAKKKKACiiigAooooAKKKKACimTzRQRGWZwiDuaqWuq2lxL5aMQc8bu9S5xTs2JtIvUUUVQwoo
ooAKKKKACiiigAooooAKKKKACiq97e29ooMzgE9FHU0llfW92P3Tcjqp61PPG9r6iur2LNFFFUMKKKKACiiigAooooAKKKKACiii
gAoqleapaW0nlu+5x1C84qzbzxXEYkiYMtSpxbsmK6vYkoooqhhRRRQAUUUUAFFFFABRRRQAUUUEgAkkADqTQAUVnnWLLzvLDk/7
QHFX1YMoZSCD0IqYzjLZiTT2FoooqhhRRRQAUUUUAFFFFABRRRQAUUUyeaKCIyzOEQdzRsA+iqNrqtpcS+WjEHPG7vV6pjJS2Emn
sFFFFUMKKKKACiiigAooooAKKKKACiiq97e29ooMzgE9FHU0m0ldg3YsUVWsr63ux+6bkdVPWrNCaauhJ3CiiimMKKKKACiiigAo
oooAKKKKACiiqV5qlpbSeW77nHULzilKSirsTaW5doqO3niuIxJEwZakoTvqhhRRRTAKKKKACiiigAooooAZNIkMTyyHCICSa4G/
vpLq8eZ2+8eB6D0rf8ZX/lwpZRthpPmf2HYVyu3tj8elceInd8phVd9DU0u5eGZZEOCDXawSLNCsinhhmuDtsDGK6fw7dBkNux91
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
ilZAFFFFMAooooAKKKKACggEYIyKKKAKv9nafuLfYbbJ6nyh/hVhESNQqIqqOgAwKdRRYApGVWGGUH6ilooAqyadp8j75LG2ZvUx
An+VTQwQwjEMUcY/2VAqSilZAFFFFMAooooAKKKKACmyxxyoUljWRT1VhkGnUUAVo9PsIzlLK3U+oiFWQAOlFFABTXjjf78aN9Rm
nUUAVBpmnBtwsLUN6iJf8KtIiIoVFVVHYDApaKLAFFFFABRRRQAUUUUAFRXFtbXAAuLeKXHTegOPzqWigCGG0tITmG2hjPqqAGpq
KKACopba3mUrLBFID1DIDUtFAFaPTrCNt0dlbIfURAVZHAwKKKLAFFFFABRRRQAUUUUAFV5rGymk8yW0gkf+80YJqxRQBHDBBCMQ
wxxj0VQKkoooACAeoBqCays5sedaQSY6bowanooAggs7SA5htoYz6qgFT0UUAFFFFABRRRQAUUUUABAIwRkVV/s7T9xb7DbZPU+U
P8KtUUWAaiJGoVEVVHQAYFOoooARlVhhlB+oqtJp2nyPvksbZm9TECf5VaooAjhghhGIYo4x/sqBUlFFABRRRQAUUUUAFFFFABRR
RQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAU
UUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUA
FFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFF
ABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRWNqeuR28zQQKHdfvM
egPpVnSdSS9G0gLIBnHrWaqxcuW5POr2NCiiitCgooooAKKKKACiiigAooooAKKKSR1jRndgqqMkntQAtFYE/iEediGMGMHGW6mt
ixuo7uASJx6j0rONWMnZEqabsieiiitCgooooAKKKKACiiigAooooAKKKgv7uKztzNMcAdB3JpN2V2GxPRWBD4gLT4eICM+nUVux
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
PbabOM9a1LZ+RUOpaJeWc5NtBcXEJPBEeWH1A/nU+nWd65UfZJ1/3oyP51jKnJdCHFnYac++yib/AGcflxViorOIw20cR6qOfrUt
d8dlc3WwUUUVQwooooAKq6xL5Ol3MgOCIzg/XirVQahB9psprf8AvoQPrSe2gnseaqCXznNWEXHI6VIdM1CKZozZXBwcZEZI/A1q
adoV3cMDMjQR99w+Y/hXBySbtYwUWYrRPI22KNnY9lGTVXLI3OQQehr0yxs4LOLy7eEL6nufqapa3pNrqEZZ4GSbHEsYGfx9a19g
0ty/Zuxx1rLkitbTpdk6N3DA1lyaZqVrOYzZ3EidnSMkEf0rZ0exupJk8yCSNMjJdSvH41j7OV9iOV3Osooor0ToCiiigAooooAK
wPG8pTTI4w2N8n8hW/WR4qsZL7TgIVLSRtuAHUjvUVE3F2Jkro4aJefX8anAwCKlt9Pv84Njc594mrd0rw+7kS3wKr2jB5P1PauJ
U5SdrGKi2cxJFIyM6RuVX7xAyB9aiikKtXp8UaRRCOOJUQdFUYFc/r+gQXAM1pC0M/UhVyjfh2/CtZUGloW4MwLWTI4optvZajHJ
sksLoEHGfKJH50VzuD7Gbiz0WiiivTOkKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKK
ACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACii
igAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAo
oooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA
KKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKK
ACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACii
igAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAo
oooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKK5vWtbYXDW1q+0LwzDqT7VE5qCuyZSUVdnSUVzuiavIZBF
cPuU9yeRXRUqdRTV0EZKSugooorQoKKKKACiiigAooooAKKKKACimzSJFE0sjbUUZJrk7zXLi4mJicxxg/KBwfxrOpVVNakSmo7n
XUVlaFqRul8qUjzB0PrWrVQmpq6Ki1JXQUUUVQwooooAKKKKACiiigAooooAKKqarfR2FoZn5J4VfU1zK6zePOJTMfoOn5VlUrRg
7MiU1E7GiqumXa3luHGAw+8KtVpFqSuik76hRRRTGFFFFABRRRQAUUUUAFFFFABRWR4g1YWIEMRHnMM5P8IrJsNYuUnzJIXUnkMa
xnXjGVjOVRJ2OtopkMiTRLIhyrDIp9bbmgUUUUAFFFFABRRRQAUUUUAFFFFABRXN61rbC4a2tX2heGYdSfanaJq8hkEVw+5T3J5F
YOvFS5TP2ivY6KiiitzQKKKKACiiigAooooAKKKKACiimzSJFE0sjbUUZJoAdRXI3muXFxMTE5jjB+UDg/jWzoWpG6XypSPMHQ+t
YxrxlLlM1UTdjVooorY0CiiigAooooAKKKKACiiigAooqpqt9HYWhmfknhV9TSbSV2Ddi3RXHLrN484lMx+g6flXT6ZdreW4cYDD
7wrKnWjN2IjUUnYtUUUVsWFFFFABRRRQAUUUUAFFFFABRRWR4g1YWIEMRHnMM5P8IqZSUVdibSV2a9FclYaxcpPmSQupPIY11UMi
TRLIhyrDIqKdVVNiYTUh9FFFalhRRRQAUUUUAFFFFABRRRQAUUVzeta2wuGtrV9oXhmHUn2qJzUFdkykoq7OkorndE1eQyCK4fcp
7k8iuipU6imroIyUldBRRRWhQUUUUAFFFFABRRRQAUUUUAFFNmkSKJpZG2ooyTXJ3muXFxMTE5jjB+UDg/jWdSqqa1IlNR3OuorK
0LUjdL5UpHmDofWtWqhNTV0VFqSugoooqhhRRRQAUUUUAFFFFAFDXb0WOnPKGxI3yp9TXBFmJ3ZzWt4kv2vrpNuVhjHyg9z61lDB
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
ACqZ0GtgcH0J9Fci8ix/eArq6xtH0iW1lWW4kRivQKSRWzWtCDjHUqCaWoUUUVuWFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFF
ABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRR
RQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAU
UUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUA
FFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFF
ABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRR
RQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAU
UUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUA
FFFFABRRRQAUUUUAFFFMmkSGF5XOFQEmgBZJEjXdI6oPUnFKrKyhlYMD0INcNf6nNeXLSOSF/hXPAFaXh/UGilEbsTG3B56e9cyx
K5rdDJVVex1FFFFdJqFFFFABRRRQAUUUUAFFFFABRRVLWb0WFi0owXPyoPek2krsTdi08sSMFeRFY9ATin15+buWWQyO7Fic5Jrp
/Dt8ZU+zyHJAypP8q56eIUpWaM41buxs0UUV0moUUUUAFFFFABRRRQAUUUUAFFFYfinU2tY1toTiRxliOwqZyUVdik7K5srNE0hj
EiFx1UHmn1wNvcusoZXIP1rs9Ju/tdqGP314b/GsqVfndmRCpzaFuiiitzQKKKKACiiigAooooAKKKKACgkAEkgAdzRXJeI9VeW7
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
VrSg4Rsy4R5UFFFFalBRRRQAUUUUAcT41DjVxkfKYxisqEe1d5q2lWupIon3qy9GQgEfnVSDw1p8ZBLzyD0Zhg/kK5Z0ZOV0ZODb
Oc0/Trm/fbAnyj7zngLWndeEs2+YLvMw6h1wp/wrp4oY4oxHGgVRwAO1OKg+v51caEUtSlBHmNzb3FjdGG5jaNx2Pce3rVy0fIrt
dR0q1v4vLuTIV7YbkfT0qhB4XsYTlbi6YejMv+FZyw76Eum+hP4bB8iUnpkY/WtaorWCO2iEUS4UfrUtdFOPLFI0irKwUUUVYwoo
ooAKKKKAPNdQDjUJ1kHzCQ5/OljA2+1dnqPh+yvrk3DtLG567CAD+YpbPQLC2cPiSUjp5hBA/DFcjoSbMfZu5z+maHc34EjnyYT/
ABkct9BUmq+FZo0MljIZsdUbhvwPeuwCgdBSMgPqPoa1VCKVi1BHmEReKQo4ZWU4IIwQa1bRs49a6bU9Asb9xJM86yD+NWAP8qba
eHbK3IPmzyY7Mw/oKxlh5dCHTZf0sEWEWeuP61ZpFUKoVRgAYApa64qySNUrIKKKKYwooooAKpa6HOkXQT73lmrtIyhlKkZBGCKT
V1YHqeYR8tyOasqpOAASx4AHeuqfwvp7Ss6yXCAnO0MMD9Kv6fpNnZHdEjM/99zk1yLDyb1MVTZg2HhmWdN95IYVPRF5b8fSs7Wv
D13YK00X7+AcllHKj3Fd5tFNeJWGNzj6NitvYRtYvkVjzS0k5HNbWnktIoXqTWxc+F9OmnMwkuImPJ2MACfXGKt2GjWtm4dWkkYd
C5H9BWP1eVyHTdzRooorsNgooooAKKKKACue8dB/sEJUfKJOfy4roahvbWG8t2gnUlG9Oo96mceaLQpK6sebwjJzirdvby3Eohgj
Luewrpo/C1ghz51yfbcP8K1bKytrOPy4I9o7nufrXMsO76mSpvqc/H4U3wEz3RWUjgKuVH19a5/VtLvNMlHnpmMn5ZF5U/4V6PtF
Q3NpFcRNHIXKMMEZ4Nayoxa0LcEefWcmcAmiupXwpp6SFo57pB/d3ggfpRWDw8iHTZv0UUV2mwUUUUAFFFFABRRRQAUUUUAFFFFA
BRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRR
QAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUU
UUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAF
FFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFA
BRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRR
QAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUU
UUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAVXvb23
tFBmcAnoo6mpZpEhieWQ4RASTXA399JdXjzO33jwPQelY1qnItNyJz5UdxZX1vdj903I6qetWa4fS7l4ZlkQ4INdrBIs0KyKeGGa
VGr7Ra7ipz5lqPooorc0CiiigAooooAKKKKACiiigAqleapaW0nlu+5x1C84pNcvRY6e8oIEjfKn1rh/OZnJZixJzk1z1qrhojKp
Pl2PQreeK4jEkTBlqSuV8PXhgnVWb92/BrqqulU9pG5UJcyCiiitSwooooAKKKKACiiigAooooACQASSAB1JrPOsWXneWHJ/2gOK
oeLtQMMS2kTYd+Xx6dhXMwykkc1y1q7i7IxnUadkeiKwZQykEHoRS1i+G7ssht3boMrW1W9OanG5pGXMrhRRRVlBRRRQAUUUUAFF
FFABRRRQAyeaKCIyzOEQdzVS11W0uJfLRiDnjd3rm/FGome+MMb/ALqI446E9zVC1lPmAg1yVMQ4ystjGVVp6HoNFU9IuvtNoCxy
68NVyuqMlJXRqndXCiiimMKKKKACiiigAooooAKKKZNIkMTyyHCICSaAIr29t7RQZnAJ6KOppLK+t7sfum5HVT1rh7++kurx5nb7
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
Rw2lpCcw20MZ9VQA1NWcKCTuyVTS3MbUPD+l3EO1EFu4GFdP6jvXHalYT6ZPtmKtGT8sinKn/A16VUUttbzKVlgikB6hkBq50lIp
xTOCsZA2MHNdpocZSwXcMbiTUsenWEbbo7K2Q+oiAqyOBgVNOjyO9xRhZ3CiiitywooooAKKKKAGTp5kEkecblI/MV5pJG8Ny8Tg
hlYgg9a9OqvNY2U0nmS2kEj/AN5owTWVSnzkSjzHB2sEs7iKFDIx7Cum0zw/bRqJL0iaTrs/hH+NbUMEEIxDDHGPRVAqSphQUdXq
Cgluc5rPhuznVpLN1t5f7pPyH/CuTdJLS4MM67HHv1+h716eQD1ANQTWVnNjzrSCTHTdGDTnRUtgcEzjLAl2UAEk+ldvApSFEPVV
A/So4LO0gOYbaGM+qoBU9FKlyXCMOUKKKK2LCiiigAooooAy/FUDz6NKEyWQh8D2rhIeuCa9PIBGCMiqv9nafuLfYbbJ6nyh/hWN
Slzu5EoXZxmn2FxfOFhXCg/M56Cums9B06GLE0YuHIwzP/Qdq1URI1Coiqo6ADAp1EKMYgoJHHa74bWMGfTpAQOTCzc/gf6VhWsm
2TYeGBwQeor01lVhhlB+oqtJp2nyPvksbZm9TECf5Up0E9gcL7HPaAhlvIsA8HJ/CurqOGCGEYhijjH+yoFSVdKnyKw4x5UFFFFa
FBRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRR
RQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAU
UUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUA
FFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFF
ABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRR
RQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAU
UUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUA
FFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRVHXb0WOnSSg/O3yp9T3pN2V2JuxU1PXI7eZoIFDuv3mP
QH0qzpOpJejaQFkAzj1rhfMO/JzzWlpkzQyrIpwVOa4frElK72MFUdzuKKZBIssSyL0YZp9d6dzoCiiigAooooAKKKKACiiigApJ
HWNGd2CqoySe1LXP+Mb7y4Us0PzP8z49PSpnLlVxSdlcWfxCPOxDGDGDjLdTWxY3Ud3AJE49R6V57E53Y5roPD915FwoY/I/Brjp
15c3vbGEKjvqdTRRRXcdAUUUUAFFFFABRRRQAUUUUAFQX93FZ25mmOAOg7k1PXF+Kr77TfmJCTHD8o9z3NZ1Z8kbkzlyo1YfEBaf
DxARn06it2N1kjV0OVYZBrzu3ckius8N3WVNux91rno1m5WkZU5tuzNqiiiuw3CiiigAooooAKKKKACiiigAqhq2pw2ACkb5W6Ln
p7mrs0iQxPK5wqAkmvPdRu3uryS4bOWbIHoOwrGtUcFpuZ1Jcq0Or0zWxcSiOdVUk8EdK2a8/s3O4HNdpo9z9os1yfnTg1nh6rl7
shU5t6MuUUUV1GoUUUUAFFFFABRRRQAUUUUAFY2p65HbzNBAod1+8x6A+lW9dvRY6dJKD87fKn1PeuD8w78nPNc9eo46IyqTa0R3
Wk6kl6NpAWQDOPWtCuH0yZoZVkU4KnNdrBIssSyL0YZooVXNWe46c+Zaj6KKK6DQKKKKACiiigAooooAKKKKAEkdY0Z3YKqjJJ7V
gz+IR52IYwYwcZbqaTxjfeXClmh+Z/mfHp6Vy0TndjmuSvVadomNSbTsj0Kxuo7uASJx6j0qeuW8P3XkXChj8j8GuprajU54lwlz
IKKKK1LCiiigAooooAKKKKACiiigCC/u4rO3M0xwB0HcmseHxAWnw8QEZ9OorK8VX32m/MSEmOH5R7nuazbdySK4qtaSl7phOo76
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
koqSsymkzzq3stRjk2SWF0CDjPlEj86K9ForF4eL6kezQUUUV0GgUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQA
UUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUU
AFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFF
FABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABR
RRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQA
UUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUU
AFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFF
FABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAVzeta2wuGtrV9oXhmHUn2rV129Fj
pzyhsSN8qfU1wRZid2c1zYibSsjKpK2iOq0TV5DIIrh9ynuTyK6KuAsyVINdnpFx9os1JOWXg1OGqN+6xUpN6MuUUUV1mwUUUUAF
FFFABRRRQAUUUUANmkSKJpZG2ooyTXJ3muXFxMTE5jjB+UDg/jV3xlfCOBLJGAaT5n+nauVUtu571x4io9kYVZPZHbaFqRul8qUj
zB0PrWrXE6bK0MqOpwVOa7OGRZYlkXowzWmHqOSs9y6crqzH0UUV0GgUUUUAFFFFABRRRQAUUUUAVNVvo7C0Mz8k8Kvqa5ldZvHn
EpmP0HT8qZ4qv/tOoGGNgY4cqPc96y4N2/HcVw16jb0OepJt6HfaZdreW4cYDD7wq1XL6Bc+RcAE4R+GrqK6aNTnjruawlzIKKKK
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
8D0HpSGYk8MRUTtnk8jNc8qsp7mUpuQseN2e9XYWwetU4yG7VOvFYsmx0Gk6slvH5UwYp1BHatWLU7KQ4E4B9CMVxqsaM81tCvKK
sWqjR3kciSLujdWHqDmnVxllNNBIHjdlI967C3k82BJCMFlBrqpVfaGsJ8w+iiitiwooooACQoySAB3NVpb+0jHzTp+Bz/KuT8Qa
pPJqU0JYqkTFQo9u9Z63BPUmuaeIadkjJ1LbHWanrUKWri23NKQQpxwPeuNOeSxJJOTUplJB+b8KiZsHJrnlUlPczlJy3JIMBuOK
vQybcHPSqUYBwamBxWTJOosdag8pUnDKwGN3UGr8V/ZyfduE/HiuLBOKFJzW8cTNaMtVGjvQQRkEEeoorl9FupoblE3EoxwVJrqK
66dTnVzaMuZBRRRWhQUUVHdSGG2llC7iiFseuBQA6SRIxl3VR6k4qtLqVnHwZgT7c1xFxqU9xK0ksjEk03z8r1NcksQ+iMXV7G54
m1UXFr9mttwVj87HuPSuc46HmpXkLAfNn0qIEZxjmsJTctWZtuWrLEBwMA4rQsrkwSrIp5U1nRgelShjWezFsdbBrNm4+ctGe+Rx
VyK7tpcbJ0JPQZwa4gmljLZ4Jz9a6I4mS3NFVZ3lFYvh26ldmgkYsAuRntW1XXCamrm0XdXCiiirGFFFZviS8kstMaWLhmYLu9M9
6UnZXE3ZXL0s8MX+slRT6E1Wk1WyQkebuI9BXDm8d2y7sSe+aUz5xyRXJLES6IydVl7xJftfXSbcrDGPlB7n1rKGCeetPkYseueK
ahBOKwlJy1Zm3dlqFsAc1q6VqH2SXJBZDwQKyIxgcVIGOalNxd0JNp3Ovi1aykAzIUJ7MKtxTwy/6uVG9ga4UmpYGdWDIxHfINdE
cVLqjRVX1O5oqlo1w9xZ5kOWU7c+tXa7Iy5ldGyd1cKKKKYwoornPF+ozW8kVtGSqsu5iO/PSpnLlVxSdlc3ZLu2jzvnQEds5qrN
rFmikqzP9BXFC6Zjyx/OgzEnhiK5XiJdEYuqxdRuJLq+luJDyx4HoPSoo8bs96R2zyeRmnRkN2rnk7me5chbB61t6TqyW8flTBin
UEdq59eKerGlGTg7oE3HY7KLU7KQ4E4B9CMVajkSRd0bqw9Qc1weeat2U00EgeN2Uj3rpjin1Rqqr6o7OimW8nmwJIRgsoNPrsTu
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
ACiiigArK8RaUdTt1EbqkqH5S3Q+xrVopNJqzE1c5CDwxfgjfNbAd8Mx/pW9pWk29gNy/PMRy5HP4elaNFRGlGLuhKKQhDdj+lZG
uaKupLuIiSYD5ZACD+PqK2KKtpNWZTVzjrbwzqkTfNLaMPUM3+FdHpFgbKNt7hnbrjoKvUVEaUYu6JUUncKKKK0KCiiigAooooAK
53xBoE19d/abWSJWbG8OSPxGBXRUVMoqSsxNJ7nK2vhi63ATzwqvfZkn9RXQ2NlBZReXAoUdz3P1NWaKUacY7CUUhpDdmH4iud1r
w013KZ7QwQSk5I5Ct9R2/CukopyipbjaucnZ+HdQjIEstsB6qx/wrprKAW1usQOcdT6mpqKmNOMXdCUUgooorQoKKKKACiiigAIy
CD0Ncjd+Fro3bvbSweUTkB2II/SuuoqZQUtxOKe5zdh4aKuGvJUZR/BHnn8a6GKJYo1jjCoijAAGAKfRRGEY7AopbEU8RljaNgjq
wwVdcg1y174UufP8yxlgRD1Ry3H0ODXXUUSgpbg0mc3p+gXUbqbiWIAddhJ/mK6QAAADgDgUUUoU4w2BRS2CiiirGFFFFABRRRQB
X1K1W9spLZzgOOD6H1rlk8Lagrn97bYzwdzf4V2NFRKnGW5LinuYmmaBFbsJbllmkHQY+Uf41tYPr+lLRTjFRVkNJLYpanYpf25h
mSKRe24HIPqCOlc1/wAIrqMUxMU9s8eeNzMD/KuyopSpxluDimY2j6RLayrLcSIxXoFJIrZoopxgoqyBJLYKKKKoYUUUUAFFFFAB
RRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQ
AUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUU
UAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFF
FFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRTZJEjXdI6oPUnFK
rKyhlYMD0INFwFooooAKKKKACiiigAooooAKKKKACiiigAopjyxIwV5EVj0BOKfRcAooooAKKKKACiiigAooooAKKKKACiiigAop
izRNIYxIhcdVB5p9FwCiiigAooooAKKKKACiiigAooooAKKKCQASSAB3NABRTI5Y5QTHIrgehzT6ACiiigAooooAKKKKACiiigAo
oooAKKKbJIka7pHVB6k4oAdRSKysoZWDA9CDS0AFFFFABRRRQAUUUUAFFFFABRRRQAUUUx5YkYK8iKx6AnFF7APooooAKKKKACii
igAooooAKKKKACiiigAoopizRNIYxIhcdVB5ouA+iiigAooooAKKKKACiiigAooooAKKKKACigkAEkgAdzTI5Y5QTHIrgehzRcB9
FFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFNkkSNd0jqg9ScUqsrKGVgwPQg0XAWiiigAooooAKKKKACiiigAooooAKKKKACimPLEj
BXkRWPQE4p9FwCiiigAooooAKKKKACiiigApk0iQwvK5wqAk0+ue8ZX3lwJZRn5pPmfB6DtUzlyq4pOyuY1/qc15ctI5IX+Fc8AV
peH9QaKURuxMbcHnp71zYHzDnnNaFrlSOa83malzHLdp3O8oqppNx9otFJPzLwat16cZKSujqTurhRRRTGFFFFABRRRQAUUUUAFU
tZvRYWLSjBc/Kg96u1xfiu++1agYUOY4fl4PBPc1nVnyxJnKyKZu5ZZDI7sWJzkmun8O3xlT7PIckDKk/wAq46EfvODWtp0rQyo6
nlTXBCbhK5zxbi7naUU2GRZYlkXowzTq9Pc6gooooAKKKKACiiigAooooAKw/FOptaxrbQnEjjLEdhWzNIkMTyyHCoCSa891G5e8
vJLh8jeeOeg9Kxrz5Y2RnUlZWJ7e5dZQyuQfrXZ6Td/a7UMfvrw3+NcJajnrW/oNz5NyAxwr8GuSjPkl5GVOVmdPRRRXonSFFFFA
BRRRQAUUUUAFFFFABXJeI9VeW7NtExEUZwcH7xre129Fjp0koP7xvlQe5rgmySSxOTzXNiJ6cqMqsuhraXeyQTh1Y4zyK7OCRZoV
lXowzXA2oIANdT4cucobdj7rWWGnZ8rIpSs7GxRRRXcdAUUUUAFFFFABRRRQAUUUUAMmkSGF5XOFQEmuIv8AU5ry5aRyQv8ACueA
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
i3doVkxkUMcUYjjQKo4AHanFQfX86WiqGUdR0q1v4vLuTIV7YbkfT0qhB4XsYTlbi6YejMv+FbtFS4Re6E0mRWsEdtEIolwo/Wpa
KKpKwwooooAKKKKACiiigDJ1Hw/ZX1ybh2ljc9dhAB/MUtnoFhbOHxJKR08wggfhitWip5I3vYXKhAoHQUjID6j6GnUVQzJ1PQLG
/cSTPOsg/jVgD/Km2nh2ytyD5s8mOzMP6CtiipcIvdC5UxFUKoVRgAYApaKKoYUUUUAFFFFABSMoZSpGQRgilooAwn8L6e0rOslw
gJztDDA/Sr+n6TZ2R3RIzP8A33OTV6ipUIrWwuVCbRTXiVhjc4+jYp9FUMw7nwvp005mElxEx5OxgAT64xVuw0a1s3Dq0kjDoXI/
oK0aKnkje9hcqCiiiqGFFFFABRRRQAVDe2sN5btBOpKN6dR71NRRuBhR+FrBDnzrk+24f4Vq2VlbWcflwR7R3Pc/WrFFSoRWyEkk
JtFQ3NpFcRNHIXKMMEZ4NT0VVhmAvhTT0kLRz3SD+7vBA/Sit+io9nHsTyoKKKKsoKKKKACiiigAooooAKKKKACiiigAooooAKKK
KACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACi
iigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigA
ooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAoooo
AKKKKACiiigAooooAKKKKACiiq97e29ooMzgE9FHU0m0ldg3YsUVWsr63ux+6bkdVPWrNCaauhJ3CiiimMKKKKACiiigAooooAKK
KKACiiqV5qlpbSeW77nHULzilKSirsTaW5doqO3niuIxJEwZakoTvqhhRRRTAKKKKACiiigAooooAKKKKACigkAEkgAdSazzrFl5
3lhyf9oDiplJR3Ym0tzQopFYMoZSCD0IpaoYUUUUAFFFFABRRRQAUUUUAFFFFABRTJ5ooIjLM4RB3NVLXVbS4l8tGIOeN3epc4p2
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
oooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA
KKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKK
ACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACii
igAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAo
rG1PXI7eZoIFDuv3mPQH0qzpOpJejaQFkAzj1rNVYuXLcnnV7GhRRRWhQUUUUAFFFFABRRRQAUUUUAFFFJI6xozuwVVGST2oAWis
CfxCPOxDGDGDjLdTWxY3Ud3AJE49R6VnGrGTsiVNN2RPRRRWhQUUUUAFFFFABRRRQAUUUUAFFFQX93FZ25mmOAOg7k0m7K7DYnor
Ah8QFp8PEBGfTqK3Y3WSNXQ5VhkGphUjPYmMlLYdRRRVlBRRRQAUUUUAFFFFABRRRQAUUVQ1bU4bABSN8rdFz09zSlJRV2JtLVl+
isbTNbFxKI51VSTwR0rZqYTU1dBGSlsFFFFWMKKKKACiiigAooooAKKKKACiisbU9cjt5mggUO6/eY9AfSpnNQV2JyUdzZorP0nU
kvRtICyAZx61oURkpK6BNNXQUUUVQwooooAKKKKACiiigAooooAKKSR1jRndgqqMkntWDP4hHnYhjBjBxlupqJ1Iw3JlJR3N+ioL
G6ju4BInHqPSp6pNNXRSdwooopgFFFFABRRRQAUUUUAFFFFABRUF/dxWduZpjgDoO5NY8PiAtPh4gIz6dRWc6sYOzJc0tzfopsbr
JGrocqwyDTq0KCiiigAooooAKKKKACiiigAooooAKKoatqcNgApG+Vui56e5qrpmti4lEc6qpJ4I6Vm6sVLlbJc0nY2aKKK0KCii
igAooooAKKKKACiiigAooooAKKxtT1yO3maCBQ7r95j0B9Ks6TqSXo2kBZAM49azVWLly3J51exoUUUVoUFFFFABRRRQAUUUUAFF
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
ayoNLQtwZgWsmRxRTbey1GOTZJYXQIOM+USPzorncH2M3FnotFFFemdIUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABR
RRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQA
UUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUU
AFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFF
FABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABR
RRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQA
UUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUU
AFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUUUAFFFFABRRRQAUUVzeta2wuGtrV9oXhmHUn2q
JzUFdkykoq7OkorndE1eQyCK4fcp7k8iuipU6imroIyUldBRRRWhQUUUUAFFFFABRRRQAUUUUAFFNmkSKJpZG2ooyTXJ3muXFxMT
E5jjB+UDg/jWdSqqa1IlNR3OuorK0LUjdL5UpHmDofWtWqhNTV0VFqSugoooqhhRRRQAUUUUAFFFFABRRRQAUVU1W+jsLQzPyTwq
+prmV1m8ecSmY/QdPyrKpWjB2ZEpqJ2NFVdMu1vLcOMBh94VarSLUldFJ31CiiimMKKKKACiiigAooooAKKKKACisjxBqwsQIYiP
OYZyf4RWTYaxcpPmSQupPIY1jOvGMrGcqiTsdbRTIZEmiWRDlWGRT623NAooooAKKKKACiiigAooooAKKKKACiub1rW2Fw1tavtC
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
SOQrfUdvwq50P5SnDsY1q+cc112gsWsBnsxA/SsKz8O6hGQJZbYD1Vj/AIV01lALa3WIHOOp9TRRpyjK7FCLTJqKKK6jUKKKKACi
iigCO5YpbyOOqoSPyrzI4aUn35r1EjIIPQ1yN34Wujdu9tLB5ROQHYgj9KwrQcrWM5xb2MRFyAe9WLTTru/bbbxFgOrHhR+Nbth4
aKuGvJUZR/BHnn8a6GKJYo1jjCoijAAGAKzhQb+IlQfU841PTL3Tm/0iEhT0ccqfxpltKcgGvSJ4jLG0bBHVhgq65Brlr3wpc+f5
ljLAiHqjluPocGidB9BuHYrWj/MD+NdnbEtbxk9SgJ/Kuf0/QLqN1NxLEAOuwk/zFdIAAABwBwKqhCUb3HTi1uFFFFdJoFFFFABR
RRQBkeL3KaJJxkMyg/nXDRAZ4r0jUrVb2yktnOA44PofWuWTwtqCuf3ttjPB3N/hXNWhKTujKcW3cyNuOat2+iahexeZFEFTGQXO
3d9K6LTNAit2EtyyzSDoMfKP8a2sH1/SlCh1kCp9zzC6t7mzn8q4iaJx2I/l61YtZc9a7vU7FL+3MMyRSL23A5B9QR0rmv8AhFdR
imJintnjzxuZgf5VM6DWwOD6E+iuReRY/vAV1dY2j6RLayrLcSIxXoFJIrZrWhBxjqVBNLUKKKK3LCiiigAooooAKKKKACiiigAo
oooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA
KKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKK
ACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACii
igAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAo
oooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA
KKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKK
ACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACii
igAooooAKKKKACiiigAooooAKKKKACiimTSJDC8rnCoCTQAskiRrukdUHqTilVlZQysGB6EGuGv9TmvLlpHJC/wrngCtLw/qDRSi
N2Jjbg89PeuZYlc1uhkqqvY6iiiiuk1CiiigAooooAKKKKACiiigAooqlrN6LCxaUYLn5UHvSbSV2JuxaeWJGCvIisegJxT68/N3
LLIZHdixOck10/h2+MqfZ5DkgZUn+Vc9PEKUrNGcat3Y2aKKK6TUKKKKACiiigAooooAKKKKACiisPxTqbWsa20JxI4yxHYVM5KK
uxSdlc2VmiaQxiRC46qDzT64G3uXWUMrkH612ek3f2u1DH768N/jWVKvzuzIhU5tC3RRRW5oFFFFABRRRQAUUUUAFFFFABQSACSQ
AO5orkvEeqvLdm2iYiKM4OD941nUqKCuTKXKrnVRyxygmORXA9Dmn1xOl3skE4dWOM8iuzgkWaFZV6MM1NKr7QUJ8w+iiitiwooo
oAKKKKACiiigAooooAKbJIka7pHVB6k4pJpEhheVzhUBJriL/U5ry5aRyQv8K54ArKrV9miJz5TuVZWUMrBgehBpa5fw/qDRSiN2
Jjbg89Peuop0qiqK44S5lcKKKK0KCiiigAooooAKKKKACiiigApjyxIwV5EVj0BOKq6zeiwsWlGC5+VB71xhu5ZZDI7sWJzkmsKt
bk0RnOpynoFFY3h2+MqfZ5DkgZUn+VbNaQmpxui4y5lcKKKKsYUUUUAFFFFABRRRQAUUUUAFMWaJpDGJELjqoPNY3inU2tY1toTi
RxliOwrnbe5dZQyuQfrXPUr8jtYylU5XY76iqmk3f2u1DH768N/jVut4yUldGid1cKKKKYwooooAKKKKACiiigAooooACQASSAB3
NMjljlBMciuB6HNcr4j1V5bs20TERRnBwfvGq2l3skE4dWOM8iuaWJSla2hk6qTsdtRTIJFmhWVejDNPrpTuahRRRQAUUUUAFFFF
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
UMpUjIIwRSaurA9TzCPluRzVlVJwACWPAA711T+F9PaVnWS4QE52hhgfpV/T9Js7I7okZn/vucmuRYeTepiqbMGw8MyzpvvJDCp6
IvLfj6Vna14eu7BWmi/fwDkso5Ue4rvNoprxKwxucfRsVt7CNrF8iseaWknI5ra08lpFC9Sa2Lnwvp005mElxEx5OxgAT64xVuw0
a1s3Dq0kjDoXI/oKx+ryuQ6buaNFFFdhsFFFFABRRRQAVz3joP8AYISo+USc/lxXQ1De2sN5btBOpKN6dR71M480WhSV1Y83hGTn
FW7e3luJRDBGXc9hXTR+FrBDnzrk+24f4Vq2VlbWcflwR7R3Pc/WuZYd31MlTfU5+PwpvgJnuispHAVcqPr61z+raXeaZKPPTMZP
yyLyp/wr0faKhubSK4iaOQuUYYIzwa1lRi1oW4I8+s5M4BNFdSvhTT0kLRz3SD+7vBA/SisHh5EOmzfooortNgooooAKKKKACiii
gAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAoo
ooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAK
KKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKA
CiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiii
gAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAoo
ooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAK
KKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKA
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
Fm5/A/0rCtZNsmw8MDgg9RXprKrDDKD9RVaTTtPkffJY2zN6mIE/ypToJ7A4X2Oe0BDLeRYB4OT+FdXUcMEMIxDFHGP9lQKkq6VP
kVhxjyoKKKK0KCiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAo
oooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA
KKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKK
ACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACii
igAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAo
oooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooA
KKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKK
ACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiqOu3osdOklB+dvlT6nvSbsrsTdipqeuR
28zQQKHdfvMegPpVnSdSS9G0gLIBnHrXC+Yd+TnmtLTJmhlWRTgqc1w/WJKV3sYKo7ncUUyCRZYlkXowzT6707nQFFFFABRRRQAU
UUUAFFFFABSSOsaM7sFVRkk9qWuf8Y33lwpZofmf5nx6elTOXKrik7K4s/iEediGMGMHGW6mtixuo7uASJx6j0rz2JzuxzXQeH7r
yLhQx+R+DXHTry5ve2MIVHfU6miiiu46AooooAKKKKACiiigAooooAKgv7uKztzNMcAdB3JqeuL8VX32m/MSEmOH5R7nuazqz5I3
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
FdEcS0rNGiqtH//Z
"""
# LOGO = JOUW ECHTE FOTO - ApstarAI747_logo.jpg
# Zet ApstarAI747_logo.jpg in dezelfde map als deze .py file
# Logo is nog steeds Home knop: 1x tik = Home, 2x tik = Chat
class Logo(AnchorLayout):
    def __init__(self, app, **kw):
        super().__init__(anchor_x='center', anchor_y='center', size_hint=(1, None), height=dp(200), **kw)
        self.app = app
        # Ingebouwde logo (zonsverduistering, geen wit randje / vierkantje)
        import base64 as _b64
        logo_bestand = os.path.join(getattr(app, 'user_data_dir', '.'), 'ApstarAI_ster_logo.png')
        try:
            with open(logo_bestand, 'wb') as _f: _f.write(_b64.b64decode(LOGO_B64))
        except Exception:
            logo_bestand = 'ApstarAI747_logo.jpg'
        if not os.path.exists(logo_bestand):
            # Zoek ook in andere plekken (Download, DCIM)
            for probeer in ['/storage/emulated/0/Download/ApstarAI747_logo.jpg', '/storage/emulated/0/DCIM/ApstarAI747_logo.jpg']:
                if os.path.exists(probeer):
                    logo_bestand = probeer
                    break
        self.midden = FloatLayout(size_hint=(1, 1))
        self.midden.pos_hint = {'center_x': 0.5, 'center_y': 0.5}
        try:
            foto = Image(source=logo_bestand, size_hint=(1, 1), pos_hint={'center_x': 0.5, 'center_y': 0.5}, allow_stretch=True, keep_ratio=True)
            self.midden.add_widget(foto)
        except:
            # Als foto niet gevonden: laat tekst zien als backup
            lab = Label(text='Apstar AI\nAI', font_size=dp(38), bold=True, color=NEON, halign='center', valign='middle', size_hint=(1, 1), pos_hint={'center_x': 0.5, 'center_y': 0.5})
            self.midden.add_widget(lab)
        self.add_widget(self.midden)
        self.taps = 0
        self.midden.bind(on_touch_down=self.tik)
    def tik(self, inst, touch):
        if not inst.collide_point(*touch.pos):
            return False
        self.taps += 1
        if self.taps == 1:
            Clock.schedule_once(self.afhandel, 0.35)
        return True
    def afhandel(self, dt):
        if self.taps >= 2:
            self.app.go('chat')
        else:
            self.app.go('home')
        self.taps = 0

def onderbalk(app):
    bar = BoxLayout(orientation='horizontal', size_hint=(1, None), height=dp(80), spacing=dp(8), padding=[dp(10), dp(6), dp(10), dp(6)])
    for icoon, naam, scherm in [('⌂', 'Home', 'home'), ('💬', 'Berichten', 'berichten'), ('▭', 'Projecten', 'projecten'), ('⚙', 'Instellingen', 'instellingen')]:
        b = Button(text=f'{icoon}\n{naam}', font_size=dp(14), bold=True, color=LICHT, background_normal='', background_color=(0.96, 0.99, 0.96, 1), size_hint=(1, 1), halign='center', valign='middle')
        b.bind(on_release=lambda x, s=scherm: app.go(s))
        bar.add_widget(b)
    return bar

class Basis(Screen):
    def __init__(self, app, naam, titel=None, scroll=False, **kw):
        super().__init__(name=naam, **kw)
        self.app = app
        hoofd = BoxLayout(orientation='vertical', padding=dp(16), spacing=dp(12), size_hint=(1, 1))
        # STERREN overal in de achtergrond, behalve in het chatvenster (dat is dicht zwart)
        import base64 as _b64s
        _ster = os.path.join(getattr(app, 'user_data_dir', '.'), 'ApstarAI_sterren.jpg')
        try:
            with open(_ster, 'wb') as _f: _f.write(_b64s.b64decode(STERREN_B64))
        except Exception:
            _ster = 'ApstarAI_sterren.jpg'
        with hoofd.canvas.before:
            Color(1, 1, 1, 1)
            Rectangle(pos=hoofd.pos, size=hoofd.size)
            self._ster_rect = Rectangle(pos=hoofd.pos, size=hoofd.size)  # gewoon wit bro, geen sterretjes achtergrond
        hoofd.bind(pos=lambda w, v: setattr(self._ster_rect, 'pos', v),
                   size=lambda w, v: setattr(self._ster_rect, 'size', v))
        hoofd.add_widget(Logo(app))
        if titel:
            t = Label(text=titel, font_size=dp(20), bold=True, color=LICHT, size_hint=(1, None), height=dp(56), halign='center', valign='middle')
            t.bind(width=lambda *a: setattr(t, 'text_size', (t.width, None)))
            t.bind(texture_size=lambda *a: setattr(t, 'height', max(dp(36), t.texture_size[1] + dp(8))))
            hoofd.add_widget(t)
        if scroll:
            # SCROLLEN bro: inhoud groeit mee, ScrollView eromheen
            self.inhoud = BoxLayout(orientation='vertical', spacing=dp(12), size_hint=(1, None), padding=[0,0,0,dp(20)])
            self.inhoud.bind(minimum_height=self.inhoud.setter('height'))
            sv = ScrollView(size_hint=(1, 1), do_scroll_x=False, do_scroll_y=True, scroll_type=['content','bars'], bar_width=dp(10), bar_color=NEON, bar_inactive_color=NEON_GLOW, scroll_wheel_distance=dp(60), scroll_timeout=100)
            sv.add_widget(self.inhoud)
            hoofd.add_widget(sv)
        else:
            self.inhoud = BoxLayout(orientation='vertical', spacing=dp(12), size_hint=(1, 1))
            hoofd.add_widget(self.inhoud)
        hoofd.add_widget(onderbalk(app))
        self.add_widget(hoofd)
    # SWIPEN bro: veeg links = volgend tabblad, rechts = vorig
    TABBLADEN = ['home','berichten','chat','tekenen','screenshot','python','natekenen','scooter','projecten','instellingen']
    def on_touch_down(self, touch):
        self._swipe_start = touch.pos
        return super().on_touch_down(touch)
    def on_touch_up(self, touch):
        start = getattr(self, '_swipe_start', None)
        self._swipe_start = None
        if start and start[1] > dp(100):
            dx = touch.pos[0] - start[0]; dy = touch.pos[1] - start[1]
            if abs(dx) > dp(70) and abs(dx) > abs(dy) * 1.5:
                i = self.TABBLADEN.index(self.name)
                j = i + 1 if dx < 0 else i - 1
                if 0 <= j < len(self.TABBLADEN):
                    self.app.sm.transition.direction = 'left' if dx < 0 else 'right'
                    self.app.go(self.TABBLADEN[j])
                    return True
        return super().on_touch_up(touch)
    def kies_bestand(self, callback, filters):
        box = BoxLayout(orientation='vertical', spacing=dp(8), padding=dp(10))
        pad = '/storage/emulated/0/Download'
        if not os.path.exists(pad):
            pad = '/storage/emulated/0'
        chooser = FileChooserListView(filters=filters, path=pad, size_hint=(1, 1))
        box.add_widget(chooser)
        rij = BoxLayout(orientation='horizontal', spacing=dp(8), size_hint=(1, None), height=dp(52))
        rij.add_widget(NeonKnop('Annuleren', lambda: popup.dismiss(), hoogte=dp(48), grootte=dp(14)))
        rij.add_widget(NeonKnop('Kies dit bestand', lambda: self._kies(chooser, popup, callback), hoogte=dp(48), grootte=dp(14)))
        box.add_widget(rij)
        popup = Popup(title='Kies bestand', content=box, size_hint=(0.95, 0.85), background_color=(1, 1, 1, 1), title_color=NEON)
        popup.open()
    def _kies(self, chooser, popup, cb):
        if chooser.selection:
            popup.dismiss()
            cb(chooser.selection[0])
    def kies_foto(self, callback):
        self.kies_bestand(callback, ['*.png', '*.jpg', '*.jpeg', '*.webp'])


# ===== Apstar AI BERICHTEN - WhatsApp stijl, inloggen op Apstar AI (Firebase) =====
FB_KEY = "AIzaSyDw_MqqHFC4CeDzLDKdhzI9aZsLXxH3Q2E"
FB_DB = "https://Apstar AI-b51b0-default-rtdb.europe-west1.firebasedatabase.app"
def _fb(url, data=None, method=None):
    import urllib.request
    req = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None,
        headers={"Content-Type":"application/json"}, method=method or ("POST" if data is not None else "GET"))
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.loads(r.read().decode() or "null")
    except urllib.error.HTTPError as e:
        raise Exception(e.read().decode())

class Berichten(Basis):
    def __init__(self, app, **kw):
        super().__init__(app, 'berichten', **kw)
        self.user = None; self.vriend = None; self.laatste = 0
        try:
            with open(os.path.join(app.user_data_dir, 'ApstarAI_account.json')) as f: self.user = json.load(f)
        except Exception: pass
        kader = NeonBox(orientation='vertical', padding=dp(12), spacing=dp(8), size_hint=(1,1))
        def veld(hint, pw=False):
            e = TextInput(hint_text=hint, password=pw, multiline=False, size_hint=(1,None), height=dp(46),
                font_size=dp(15), foreground_color=LICHT, background_color=(1,1,1,1),
                background_normal='', background_active='', hint_text_color=(0.09,0.65,0.29,0.6), cursor_color=NEON)
            kader.add_widget(e); return e
        self.naam_e = veld('Jouw naam (bijv. Glenn)')
        self.email_e = veld('E-mail')
        self.ww_e = veld('Wachtwoord (min. 6 tekens)', pw=True)
        rij = BoxLayout(spacing=dp(8), size_hint=(1,None), height=dp(50))
        rij.add_widget(NeonKnop('Account aanmaken', lambda: self.auth(True), hoogte=dp(50), grootte=dp(13)))
        rij.add_widget(NeonKnop('Inloggen', lambda: self.auth(False), hoogte=dp(50), grootte=dp(13)))
        kader.add_widget(rij)
        self.vriend_e = veld('E-mail van je vader / vriend')
        kader.add_widget(NeonKnop('Zoek vriend', self.zoek, hoogte=dp(46), grootte=dp(14)))
        self.scroll = ScrollView(size_hint=(1,1), do_scroll_x=False)
        self.lijst = BoxLayout(orientation='vertical', size_hint_y=None, spacing=dp(8), padding=dp(4))
        self.lijst.bind(minimum_height=self.lijst.setter('height'))
        self.scroll.add_widget(self.lijst); kader.add_widget(self.scroll)
        typ = BoxLayout(spacing=dp(8), size_hint=(1,None), height=dp(54))
        self.typ_e = TextInput(hint_text='Bericht...', multiline=False, font_size=dp(16),
            foreground_color=LICHT, background_color=(1,1,1,1), background_normal='',
            background_active='', hint_text_color=(0.09,0.65,0.29,0.6), cursor_color=NEON)
        self.typ_e.bind(on_text_validate=lambda *_: self.stuur())
        knop = NeonKnop('➤', self.stuur, hoogte=dp(54), grootte=dp(22)); knop.size_hint=(None,1); knop.width=dp(62)
        typ.add_widget(self.typ_e); typ.add_widget(knop); kader.add_widget(typ)
        self.inhoud.add_widget(kader)
        if self.user:
            self.naam_e.text = self.user.get('naam',''); self.email_e.text = self.user.get('email','')
            self.bubbel('Welkom terug bro, zoek je vriend op e-mail.', False)
        else:
            self.bubbel('Maak een Apstar AI account aan, je vader doet hetzelfde.', False)
        Clock.schedule_interval(lambda dt: self.laad(), 3)
    def bubbel(self, tekst, mijn):
        rij = BoxLayout(size_hint_y=None, height=dp(54))
        b = NeonBox(orientation='vertical', padding=dp(10), size_hint=(0.78,None))
        lab = Label(text=tekst, color=LICHT, font_size=dp(15), halign='left', valign='middle',
                    text_size=(Window.width*0.62, None))
        lab.bind(texture_size=lambda w,v: setattr(b,'height',v[1]+dp(20)))
        b.bind(height=lambda w,v: setattr(rij,'height',v))
        b.add_widget(lab)
        if mijn: rij.add_widget(Label(size_hint=(0.22,1))); rij.add_widget(b)
        else: rij.add_widget(b); rij.add_widget(Label(size_hint=(0.22,1)))
        self.lijst.add_widget(rij)
        Clock.schedule_once(lambda *_: setattr(self.scroll,'scroll_y',0), 0.05)
    def _auth_werk(self, nieuw, email, ww, naam):
        try:
            d=_fb(f"https://identitytoolkit.googleapis.com/v1/accounts:{'signUp' if nieuw else 'signInWithPassword'}?key={FB_KEY}",
                  {"email":email,"password":ww,"returnSecureToken":True})
            self.user={"uid":d["localId"],"token":d["idToken"],"email":email,"naam":naam}
            with open(os.path.join(self.app.user_data_dir,'ApstarAI_account.json'),'w') as f: json.dump(self.user,f)
            _fb(f"{FB_DB}/users/{d['localId']}.json?auth={d['idToken']}",{"naam":naam,"email":email},method="PUT")
            Clock.schedule_once(lambda *_: self.bubbel(f"✅ Ingelogd als {naam} bro", False))
        except Exception as e:
            fout=str(e)
            for code,tekst in [("EMAIL_EXISTS","Dit e-mail heeft al een account bro, klik Inloggen."),("INVALID_EMAIL","E-mail klopt niet, check @ en .nl/.com"),("WEAK_PASSWORD","Wachtwoord te kort, min. 6 tekens."),("MISSING_PASSWORD","Vul een wachtwoord in bro."),("MISSING_EMAIL","Vul je e-mail in bro."),("OPERATION_NOT_ALLOWED","Email/Password staat uit in Firebase."),("INVALID_LOGIN_CREDENTIALS","E-mail of wachtwoord klopt niet."),("EMAIL_NOT_FOUND","Geen account met dit e-mail, klik Account aanmaken."),("INVALID_PASSWORD","Wachtwoord klopt niet.")]:
                if code in fout: fout=tekst; break
            Clock.schedule_once(lambda *_,f=fout: self.bubbel("❌ "+f, False))
    def auth(self, nieuw):
        email=self.email_e.text.strip(); ww=self.ww_e.text.strip()
        naam=self.naam_e.text.strip() or email.split('@')[0]
        if '@' not in email or '.' not in email.split('@')[-1]:
            self.bubbel('❌ Vul een echt e-mail in bro, bijv. naam@gmail.com', False); return
        if len(ww) < 6:
            self.bubbel('❌ Wachtwoord moet min. 6 tekens zijn bro.', False); return
        self.bubbel('⏳ Bezig bro...', False)
        threading.Thread(target=self._auth_werk,args=(nieuw,email,ww,naam),daemon=True).start()
    def _zoek_werk(self, doel):
        try:
            users=_fb(f"{FB_DB}/users.json?auth={self.user['token']}") or {}
            for uid,u in users.items():
                if u.get('email','').lower()==doel:
                    self.vriend={"uid":uid,"naam":u.get('naam',doel)}; self.laatste=0
                    Clock.schedule_once(lambda *_: (self.lijst.clear_widgets(), self.bubbel(f"💬 {self.vriend['naam']}",False), self.laad()))
                    return
            Clock.schedule_once(lambda *_: self.bubbel("❌ Niet gevonden, hij moet eerst een Apstar AI account maken.",False))
        except Exception:
            Clock.schedule_once(lambda *_: self.bubbel("❌ Eerst inloggen bro.",False))
    def zoek(self):
        if not self.user: self.bubbel("Eerst inloggen bro.",False); return
        threading.Thread(target=self._zoek_werk,args=(self.vriend_e.text.strip().lower(),),daemon=True).start()
    def chat_id(self):
        a,b=sorted([self.user['uid'],self.vriend['uid']]); return a+"_"+b
    def _laad_werk(self):
        try:
            d=_fb(f"{FB_DB}/berichten/{self.chat_id()}.json?auth={self.user['token']}") or {}
            msgs=sorted(d.values(),key=lambda m:m.get('tijd',0))
            for m in [m for m in msgs if m.get('tijd',0)>self.laatste]:
                mijn=m.get('van')==self.user['uid']
                Clock.schedule_once(lambda *_,t=m.get('tekst',''),mj=mijn: self.bubbel(t,mj))
            if msgs: self.laatste=msgs[-1].get('tijd',0)
        except Exception: pass
    def laad(self):
        if self.user and self.vriend:
            threading.Thread(target=self._laad_werk,daemon=True).start()
    def stuur(self):
        t=self.typ_e.text.strip()
        if not t: return
        if not self.vriend: self.bubbel("Zoek eerst je vriend bro.",False); return
        self.typ_e.text=''
        import time
        threading.Thread(target=lambda: (_fb(f"{FB_DB}/berichten/{self.chat_id()}.json?auth={self.user['token']}",
            {"van":self.user['uid'],"naam":self.user['naam'],"tekst":t,"tijd":int(time.time()*1000)}), self.laad()),daemon=True).start()

class Home(Basis):
    def __init__(self, app, **kw):
        super().__init__(app, 'home', **kw)
        grid = GridLayout(cols=2, rows=2, spacing=dp(12), size_hint=(1, None), height=dp(180))
        grid.add_widget(NeonKnop('Screenshot\nanalyseren', lambda: app.go('screenshot'), hoogte=dp(84), grootte=dp(15)))
        grid.add_widget(NeonKnop('Python Codes\nSchrijven', lambda: app.go('python'), hoogte=dp(84), grootte=dp(15)))
        grid.add_widget(NeonKnop('Grafisch\nTekenen', lambda: app.go('tekenen'), hoogte=dp(84), grootte=dp(15)))
        grid.add_widget(NeonKnop('Na-tekenen van\nscreenshot', lambda: app.go('natekenen'), hoogte=dp(84), grootte=dp(15)))
        self.inhoud.add_widget(grid)
        self.inhoud.add_widget(NeonKnop('🎤  Chat met Apstar AI via mic', lambda: app.go('chat'), hoogte=dp(60), grootte=dp(16)))
        # Status - laat zien of checkpoint + openai verbonden zijn
        self.status_label = Label(text='', font_size=dp(13), color=NEON, halign='center', size_hint=(1, None), height=dp(30))
        self.inhoud.add_widget(self.status_label)
        self.inhoud.add_widget(Label(size_hint=(1, 1)))
    def on_enter(self):
        # Update status als je op Home komt
        openai_ok = bool(self.app.openai_key and self.app.openai_key.startswith('sk-'))
        groq_ok = bool(getattr(self.app,'groq_key','') and self.app.groq_key.startswith('gsk_'))
        meta_ok = bool(getattr(self.app,'meta_key','') and self.app.meta_key.startswith('LLM_'))
        ai_naam = '+'.join([n for n,ok in [('OpenAI',openai_ok),('Groq',groq_ok),('Meta',meta_ok)] if ok]) or 'AI'
        openai_ok = openai_ok or groq_ok or meta_ok
        check_ok = bool(self.app.checkpoint_tekst and len(self.app.checkpoint_tekst.strip()) > 10)
        if openai_ok and check_ok:
            self.status_label.text = f'✅ Apstar AI Checkpoint + {ai_naam} VERBONDEN'
        elif openai_ok and not check_ok:
            self.status_label.text = f'⚠️ {ai_naam} OK, maar checkpoint nog niet verbonden'
        elif check_ok and not openai_ok:
            self.status_label.text = '⚠️ Checkpoint OK, maar AI key mist nog'
        else:
            self.status_label.text = '❌ Checkpoint + AI nog niet verbonden'

class Chat(Basis):
    def __init__(self, app, **kw):
        super().__init__(app, 'chat', **kw)
        buiten = NeonBox(orientation='vertical', padding=dp(14), spacing=dp(12), size_hint=(1, 1))
        self.scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False, do_scroll_y=True, scroll_type=['content', 'bars'], bar_width=dp(12), bar_color=NEON, bar_inactive_color=NEON_GLOW, scroll_wheel_distance=dp(60), scroll_timeout=100)
        self.lijst = BoxLayout(orientation='vertical', spacing=dp(10), size_hint_y=None, padding=[0, dp(4), 0, dp(4)])
        self.lijst.bind(minimum_height=self.lijst.setter('height'))
        self.scroll.add_widget(self.lijst)
        buiten.add_widget(self.scroll)
        self.msg('Hey Apstar AI maak een\ndrone game in Bergen\nop Zoom,', False)
        self.msg('Ja bro ik bouw hem\nmet graphics als CoD\nAmsterdam.', True)
        typ = BoxLayout(orientation='horizontal', spacing=dp(8), size_hint=(1, None), height=dp(58))
        self.veld = TextInput(hint_text='Typ hier met Apstar AI...', font_size=dp(16), foreground_color=LICHT, background_color=(0.96, 0.99, 0.96, 1), background_normal='', background_active='', hint_text_color=(0.09, 0.65, 0.29, 1), size_hint=(1, 1), multiline=False, on_text_validate=self.verstuur)
        typ.add_widget(self.veld)
        stuur = NeonKnop('➤', self.verstuur, hoogte=dp(58), grootte=dp(24))
        stuur.size_hint = (None, 1)
        stuur.width = dp(62)
        typ.add_widget(stuur)
        buiten.add_widget(typ)
        buiten.add_widget(NeonKnop('🎤  Praat met Apstar AI via mic', lambda: app.say('Mic aan'), hoogte=dp(56), grootte=dp(15)))
        self.inhoud.add_widget(buiten)
    def msg(self, tekst, van_ApstarAI):
        # FIX SCROLL: bubbel groeit nu mee met de ECHTE teksthoogte (wrapping meegerekend)
        # Oude code telde alleen enters, dus lange zinnen liepen over elkaar heen.
        rij = BoxLayout(orientation='horizontal', size_hint_y=None, height=dp(60), spacing=dp(6))
        # Bubbel: breedte vast, hoogte groeit mee
        bubbel = NeonBox(orientation='vertical', padding=dp(12), spacing=dp(2), size_hint=(None, None), width=dp(250))
        bubbel.bind(minimum_height=bubbel.setter('height'))
        if van_ApstarAI:
            # Apstar AI bro: gewone Label, bubbel groeit VOL mee met tekst.
            # Geen TextInput meer: die selecteerde blauw en blokkeerde scrollen.
            # Scrollen doe je nu in de hele chat, je leest het hele bericht.
            lab = Label(text=tekst, font_size=dp(15), color=WIT, halign='left', valign='top',
                size_hint=(1, None), text_size=(dp(226), None))
            def _groei_ApstarAI(*a):
                lab.height = max(dp(28), lab.texture_size[1] + dp(6))
                bubbel.height = lab.height + dp(24)
                rij.height = bubbel.height
            lab.bind(texture_size=_groei_ApstarAI)
            Clock.schedule_once(_groei_ApstarAI, 0.02)
            bubbel.add_widget(lab)
        else:
            # Jij = korte tekst -> gewone Label die meegroeit
            lab = Label(text=tekst, font_size=dp(15), color=WIT, halign='left', valign='top',
                size_hint=(1, None), text_size=(dp(226), None))
            def _groei(*a):
                lab.height = max(dp(28), lab.texture_size[1] + dp(6))
                bubbel.height = lab.height + dp(24)
                rij.height = bubbel.height
            lab.bind(texture_size=_groei)
            Clock.schedule_once(_groei, 0.02)
            bubbel.add_widget(lab)
        rij.height = bubbel.height
        # Rij-hoogte blijft volgen als bubbel groeit
        bubbel.bind(height=lambda *a: setattr(rij, 'height', bubbel.height))
        if van_ApstarAI:
            rij.add_widget(Label(size_hint=(1, None), height=dp(10)))
            rij.add_widget(bubbel)
        else:
            rij.add_widget(bubbel)
            rij.add_widget(Label(size_hint=(1, None), height=dp(10)))
        self.lijst.add_widget(rij)
        # Hele chat scrollt naar beneden, en ScrollView werkt nu met vinger/muiswiel
        Clock.schedule_once(lambda dt: setattr(self.scroll, 'scroll_y', 0), 0.15)
        Clock.schedule_once(lambda dt: setattr(self.scroll, 'scroll_y', 0), 0.35)
        return rij
    def verstuur(self, *a):
        t = self.veld.text.strip()
        if not t:
            return
        tl = t.lower()
        self.msg(t, False)
        self.veld.text = ''
        # SCOOTER GAME: als je zegt "maak een scooter game" -> ga naar scooter game
        if 'scooter' in tl and ('game' in tl or 'spel' in tl or 'maak' in tl):
            def ga_scooter(dt):
                self.app.go('scooter')
                self.msg('Ja bro, ik heb een scooter game gemaakt!\nGa naar Scooter Game en tik op START GAME.\nJe rijdt door Bergen op Zoom!', True)
            Clock.schedule_once(ga_scooter, 0.8)
            return
        if 'game' in tl or 'spel' in tl:
            def ga_game(dt):
                self.app.go('scooter')
                self.msg('Ja bro, ik bouw een game voor je!\nKijk bij Scooter Game, tik op START GAME.', True)
            Clock.schedule_once(ga_game, 0.8)
            return
        # ECHT BOUWEN: als je zegt "teken een limousine" -> teken + maak .py
        if 'teken' in tl:
            wat = tl.replace('teken', '').replace('een', '').replace('een', '').strip()
            # Haal "een limousine" eruit
            if 'limo' in tl:
                wat = 'limousine'
            elif 'drone' in tl:
                wat = 'drone'
            elif 'huis' in tl or 'villa' in tl:
                wat = 'huis'
            elif not wat:
                wat = 'tekening'
            py_pad, _ = maak_teken_py(wat)
            # Ga naar Tekenen scherm en teken hem daar
            def ga_tekenen(dt):
                self.app.go('tekenen')
                # Zoek Tekenen scherm en teken
                for s in self.app.sm.screens:
                    if s.name == 'tekenen':
                        s.teken_ding(wat, py_pad)
                self.msg(f'Ja bro, ik heb een {wat} getekend!\n.py bestand gemaakt:\n{py_pad}\nKijk bij Grafisch Tekenen.', True)
            Clock.schedule_once(ga_tekenen, 0.8)
            return
        if heeft_ai_key(self.app):
            denk_rij = self.msg('Apstar AI denkt na...', True)
            threading.Thread(target=self.openai_vraag, args=(t, denk_rij), daemon=True).start()
        else:
            Clock.schedule_once(lambda dt: self.antwoord(t), 0.6)
    def openai_vraag(self, vraag, denk_rij):
        # HIER gebeurt de verbinding: checkpoint + openai samen
        ant = ApstarAI_chat(self.app, vraag, self.app.checkpoint_tekst)
        def zet():
            try:
                self.lijst.remove_widget(denk_rij)
            except:
                pass
            self.msg(ant, True)
        Clock.schedule_once(lambda dt: zet(), 0)
    def antwoord(self, vraag):
        v = vraag.lower()
        if 'groq' in v or 'verbonden' in v or 'openai' in v or 'key' in v:
            g = 'JA' if (getattr(self.app,'groq_key','') or '').startswith('gsk_') else 'NEE'
            o = 'JA' if (getattr(self.app,'openai_key','') or '').startswith('sk-') else 'NEE'
            self.msg(f'Groq verbonden: {g}\nOpenAI verbonden: {o}\n\nAls er NEE staat bro: ga naar Instellingen, plak je Groq key (begint met gsk_) en druk Opslaan.', True)
            return
        if 'drone' in v and 'bergen' in v:
            ant = 'Ja bro ik bouw hem\nmet graphics als CoD\nAmsterdam.'
        elif 'drone' in v:
            ant = 'Ja bro, ik teken nu\neen drone voor je\nin Bergen op Zoom.'
        elif 'python' in v or 'code' in v:
            ant = 'Ja bro, ik schrijf\nnu een Python code\nvoor je.'
        elif 'teken' in v:
            ant = 'Ja bro, ik teken hem\nnu in Grafisch\nTekenen.'
        elif 'screenshot' in v:
            ant = 'Stuur je screenshot\nmaar, ik analyseer\nhem gelijk.'
        elif 'game' in v or 'spel' in v:
            ant = 'Ja bro, we bouwen\ndie 747 game samen.'
        elif 'hallo' in v or 'hey' in v or 'hoi' in v or 'yo' in v:
            ant = 'Yo bro! Ik ben er.\nWat gaan we bouwen?'
        else:
            ant = 'Bro ik ben nog niet verbonden met Groq of OpenAI, daarom kan ik nog niet echt antwoorden.\nGa naar Instellingen en plak je Groq key (gsk_...), druk Opslaan, dan praat ik echt met je.'
        self.msg(ant, True)

class TekenCanvas(Widget):
    def __init__(self, wat, **kw):
        super().__init__(**kw); self.wat = wat.lower(); self.bind(pos=self.teken, size=self.teken)
    def teken(self, *a):
        self.canvas.clear(); x,y,w,h = self.x,self.y,self.width,self.height
        if w < 50 or h < 50: return
        px = lambda f: x + w*f; py = lambda f: y + h*f
        with self.canvas:
            Color(1,1,1,1); Rectangle(pos=(x,y), size=(w,h))
            Color(0.2,1,0.2,1); lw = max(2, w*0.006)
            if 'sport' in self.wat or 'race' in self.wat or 'ferrari' in self.wat or 'lambo' in self.wat:
                # SPORTWAGEN bro: laag, scherp, spoiler, geen limo!
                b = y + h*0.32
                def q(fx, fy): return (px(fx), b + w*fy)
                pts = []
                for fx, fy in [(.04,.05),(.04,.09),(.22,.12),(.38,.20),(.58,.20),(.72,.13),(.90,.15),(.96,.17),(.96,.05),(.84,.05)]:
                    pts += list(q(fx, fy))
                Line(points=pts, width=lw)
                Line(points=list(q(.90,.15))+list(q(.97,.22))+list(q(.88,.22)), width=lw)  # spoiler
                Line(points=list(q(.04,.05))+list(q(.16,.05)), width=lw)
                Line(points=list(q(.34,.05))+list(q(.66,.05)), width=lw)
                Line(points=list(q(.40,.13))+list(q(.46,.185))+list(q(.56,.185))+list(q(.62,.13))+list(q(.40,.13)), width=lw*.7)  # raam
                for c in (.25,.75):
                    Line(circle=(px(c), b+w*.055, w*.055), width=lw)
                    Line(circle=(px(c), b+w*.055, w*.022), width=lw*.7)
                Line(points=[px(.03),b-w*.015,px(.97),b-w*.015], width=lw*.6)
            elif 'limo' in self.wat or 'auto' in self.wat or 'wagen' in self.wat:
                # schaal op breedte bro, anders wordt hij plat
                b = y + h*0.32  # onderkant wielen
                def q(fx, fy): return (px(fx), b + w*fy)
                pts = []
                for fx, fy in [(.05,.07),(.05,.13),(.16,.15),(.26,.24),(.74,.24),(.85,.15),(.95,.13),(.95,.07),(.83,.07)]:
                    pts += list(q(fx, fy))
                Line(points=pts, width=lw)
                Line(points=list(q(.05,.07))+list(q(.17,.07)), width=lw)
                Line(points=list(q(.35,.07))+list(q(.65,.07)), width=lw)
                for a,bb in [(.30,.42),(.45,.57),(.60,.70)]:
                    Line(rectangle=(px(a), b+w*.16, w*(bb-a), w*.055), width=lw*.7)
                for c in (.26,.74):
                    Line(circle=(px(c), b+w*.07, w*.07), width=lw)
                    Line(circle=(px(c), b+w*.07, w*.028), width=lw*.7)
                Line(points=[px(.04),b-w*.015,px(.96),b-w*.015], width=lw*.6)
            elif 'drone' in self.wat:
                Line(rectangle=(px(.38),py(.44),w*.24,h*.14), width=lw)
                for cx,cy in [(.18,.72),(.82,.72),(.18,.28),(.82,.28)]:
                    Line(points=[px(.5),py(.51),px(cx),py(cy)], width=lw*.8)
                    Line(ellipse=(px(cx)-w*.11,py(cy)-h*.035,w*.22,h*.07), width=lw)
                Line(circle=(px(.5),py(.36),w*.045), width=lw)
            elif 'huis' in self.wat or 'villa' in self.wat:
                Line(rectangle=(px(.28),py(.28),w*.44,h*.36), width=lw)
                Line(points=[px(.22),py(.64),px(.5),py(.86),px(.78),py(.64)], width=lw)
                Line(rectangle=(px(.45),py(.28),w*.10,h*.20), width=lw*.8)
                Line(rectangle=(px(.33),py(.50),w*.09,h*.09), width=lw*.7)
                Line(rectangle=(px(.58),py(.50),w*.09,h*.09), width=lw*.7)
            else:
                Line(circle=(px(.5),py(.55),w*.22), width=lw)
                Line(circle=(px(.5),py(.55),w*.15), width=lw*.7)
            Color(0.2,1,0.2,0.5); Line(rounded_rectangle=(x+4,y+4,w-8,h-8,18), width=lw*.7)

class Tekenen(Basis):
    def __init__(self, app, **kw):
        super().__init__(app, 'tekenen', 'Grafisch Tekenen', **kw)
        self.teken_veld = NeonBox(orientation='vertical', padding=dp(12), size_hint=(1, 1))
        self.teken_label = Label(text='✦  Apstar AI TEKENING  ✦\n\nZeg in Chat: teken een limousine\nDan teken ik hem hier\nEN maak ik een .py bestand', font_size=dp(15), color=NEON, halign='center', valign='middle', size_hint=(1, 1))
        self.teken_veld.add_widget(self.teken_label)
        self.inhoud.add_widget(self.teken_veld)
        self.inhoud.add_widget(NeonKnop('TEKENING OPSLAAN ALS JPEG', self.sla_jpeg_op, hoogte=dp(60), grootte=dp(16)))
        self.laatste_py = ''
        self.laatste_wat = 'tekening'
        if getattr(app, 'laatste_tekening', ''):
            Clock.schedule_once(lambda dt: self.teken_ding(app.laatste_tekening, app.laatste_tekening_py), 0.2)
    def teken_ding(self, wat, py_pad):
        # Teken echt op het scherm + laat zien welk .py bestand gemaakt is
        self.teken_veld.clear_widgets()
        if 'limo' in wat.lower():
            tekst = '✦  LIMOUSINE  ✦\n\n[========== LIMO ==========]\n|  [__]  [__]  [__]  [__]  |\n|======================|\n   ( O )          ( O )\n\nApstarAI heeft hem getekend!'
        elif 'drone' in wat.lower():
            tekst = '✦  DRONE  ✦\n\n   ( )       ( )\n    \\       /\n  [====DRONE====]\n    /       \\ \n   ( )       ( )\n\nApstarAI heeft hem getekend!'
        elif 'huis' in wat.lower() or 'villa' in wat.lower():
            tekst = '✦  VILLA  ✦\n\n       /\\\n      /  \\\n     /____\\\n    |  ___  |\n    | |___| |\n    |_______|\n\nApstarAI heeft hem getekend!'
        else:
            tekst = f'✦  {wat.upper()}  ✦\n\n[ Apstar AI tekening ]\n\nApstarAI heeft {wat} getekend!'
        self.teken_veld.add_widget(Label(text='Apstar AI: ' + wat.upper()[:26], font_size=dp(15), color=NEON, halign='center', size_hint=(1, None), height=dp(34)))
        self.teken_veld.add_widget(TekenCanvas(wat, size_hint=(1, 1)))
        self.teken_veld.add_widget(Label(text='Apstar AI heeft hem getekend!', font_size=dp(13), color=LICHT, halign='center', size_hint=(1, None), height=dp(30)))
        self.laatste_py = py_pad
        self.laatste_wat = wat
        self.app.laatste_tekening = wat
        self.app.laatste_tekening_py = py_pad
        self.app.sla_op()
        rij = BoxLayout(orientation='horizontal', spacing=dp(8), size_hint=(1, None), height=dp(52))
        rij.add_widget(NeonKnop('Teken met Apstar AI', lambda: self.app.say('Teken'), hoogte=dp(52), grootte=dp(13)))
        rij.add_widget(NeonKnop('Kleuren', lambda: self.app.say('Kleuren'), hoogte=dp(52), grootte=dp(13)))
        rij.add_widget(NeonKnop('JPEG', self.sla_jpeg_op, hoogte=dp(52), grootte=dp(13)))
        if not getattr(self, '_rij_erbij', False):
            self.inhoud.add_widget(rij)
            self._rij_erbij = True
    def sla_jpeg_op(self, *a):
        if self.laatste_wat == 'tekening':
            self.teken_veld.add_widget(Label(text='Eerst bouwen bro:\nteken een limousine', font_size=dp(14), color=(1,0.3,0.3,1), halign='center', size_hint=(1, None), height=dp(56)))
            return
        pad, fout = sla_widget_jpeg_op(self.teken_veld, self.laatste_wat)
        if pad:
            self.teken_veld.add_widget(Label(text='JPEG opgeslagen bro:\n' + pad, font_size=dp(13), color=NEON, halign='center', size_hint=(1, None), height=dp(52)))
        else:
            self.teken_veld.add_widget(Label(text='FOUT jpeg: ' + str(fout), font_size=dp(13), color=(1,0.3,0.3,1), halign='center', size_hint=(1, None), height=dp(52)))

class ScreenshotScherm(Basis):
    def __init__(self, app, **kw):
        super().__init__(app, 'screenshot', 'Screenshot analyseren', **kw)
        buiten = NeonBox(orientation='vertical', padding=dp(16), spacing=dp(12), size_hint=(1, 1))
        buiten.add_widget(Label(text='Screenshot voorbeeld', font_size=dp(14), color=LICHT, halign='left', size_hint=(1, None), height=dp(24)))
        self.foto_box = NeonBox(orientation='vertical', padding=dp(8), size_hint=(1, None), height=dp(190))
        self.foto_label = Label(text='[ nog geen screenshot ]\nTik op Upload screenshot', font_size=dp(14), color=WIT, halign='center', valign='middle')
        self.foto_box.add_widget(self.foto_label)
        buiten.add_widget(self.foto_box)
        self.analyse = Label(text='Apstar AI analyse:\nNog niks geupload.\nUpload een screenshot en tik Analyseer.', font_size=dp(15), color=LICHT, halign='left', valign='top', size_hint=(1, None))
        self.analyse.bind(width=lambda *a: setattr(self.analyse, 'text_size', (self.analyse.width, None)))
        self.analyse.bind(texture_size=lambda *a: setattr(self.analyse, 'height', max(dp(90), self.analyse.texture_size[1] + dp(12))))
        self.analyse_scroll = ScrollView(size_hint=(1, 1), do_scroll_x=False, do_scroll_y=True, scroll_type=['content','bars'], bar_width=dp(12), bar_color=NEON, bar_inactive_color=NEON_GLOW)
        self.analyse_scroll.add_widget(self.analyse)
        buiten.add_widget(self.analyse_scroll)
        chatrij = BoxLayout(orientation='horizontal', spacing=dp(8), size_hint=(1, None), height=dp(52))
        self.chat_input = TextInput(hint_text='Chat met Apstar AI over deze foto...', multiline=False, font_size=dp(14), foreground_color=LICHT, background_color=(0.96, 0.99, 0.96, 1))
        self.chat_input.bind(on_text_validate=lambda *a: self.chat_over_foto())
        chatrij.add_widget(self.chat_input)
        chatrij.add_widget(NeonKnop('Verstuur', self.chat_over_foto, hoogte=dp(52), grootte=dp(13)))
        buiten.add_widget(chatrij)
        rij = BoxLayout(orientation='horizontal', spacing=dp(8), size_hint=(1, None), height=dp(52))
        rij.add_widget(NeonKnop('⬆ Upload screenshot', self.upload, hoogte=dp(52), grootte=dp(13)))
        rij.add_widget(NeonKnop('🎯 Analyseer met Apstar AI', self.analyseer, hoogte=dp(52), grootte=dp(13)))
        buiten.add_widget(rij)
        self.inhoud.add_widget(buiten)
        self.pad = None
    def upload(self):
        self.kies_foto(self.na_upload)
    def na_upload(self, pad):
        self.pad = pad
        self.foto_box.clear_widgets()
        img = Image(source=pad, size_hint=(1, 1), allow_stretch=True, keep_ratio=True)
        self.foto_box.add_widget(img)
        self.analyse.text = 'Apstar AI analyse:\nScreenshot geladen.\nTik op Analyseer met Apstar AI.'
    def _zet_analyse(self, tekst):
        self.analyse.text = tekst
        Clock.schedule_once(lambda dt: setattr(self.analyse_scroll, 'scroll_y', 0), 0.15)
    def analyseer(self):
        self.chat_over_foto('Analyseer deze screenshot/foto. Wat zie je echt, wat is fout, wat moet ik doen?')
    def chat_over_foto(self, vraag=None):
        if not self.pad:
            self._zet_analyse('Apstar AI analyse:\nUpload eerst een screenshot bro.')
            return
        vraag = (vraag or self.chat_input.text or '').strip() or 'Wat zie je op deze foto?'
        self.chat_input.text = ''
        oud = self.analyse.text
        self._zet_analyse(oud + '\n\nJij: ' + vraag + '\nApstarAI denkt na... foto analyseren...')
        def werk():
            ant = ApstarAI_analyseer_foto(self.app, self.pad, vraag)
            Clock.schedule_once(lambda dt: self._zet_analyse(oud + '\n\nJij: ' + vraag + '\n\nApstarAI: ' + ant), 0)
        threading.Thread(target=werk, daemon=True).start()

class PythonScherm(Basis):
    # ONDER DIT TABBLAD: alleen chatvenster + 1 BOUW knop. Geen andere knoppen / tabbladen hier.
    def __init__(self, app, **kw):
        super().__init__(app, 'python', 'Python programma\'s schrijven', **kw)
        # CHATVENSTER - hier staat wat jij zegt en wat Apstar AI bouwt
        self.chat_box = NeonBox(orientation='vertical', padding=dp(10), spacing=dp(6), size_hint=(1, 1))
        self.chat_label = Label(text='Apstar AI: Hey bro, typ wat ik moet bouwen.\nBijv: teken een auto / teken een dier / teken een huis / bouw een scooter game\nDruk dan op BOUW.', font_size=dp(14), color=LICHT, halign='left', valign='top', size_hint=(1, None))
        self.chat_label.bind(texture_size=lambda *a: setattr(self.chat_label, 'height', self.chat_label.texture_size[1] + dp(10)))
        self.chat_scroll = ScrollView(size_hint=(1, 1))
        self.chat_scroll.add_widget(self.chat_label)
        self.chat_box.add_widget(self.chat_scroll)
        self.inhoud.add_widget(self.chat_box)
        # TYPVELD
        self.teken_prompt = TextInput(hint_text='Typ hier tegen Apstar AI: teken een auto... / bouw een scooter game...', font_size=dp(15), foreground_color=LICHT, background_color=(0.96, 0.99, 0.96, 1), background_normal='', background_active='', hint_text_color=(0.09, 0.65, 0.29, 1), size_hint=(1, None), height=dp(56), multiline=False, on_text_validate=self.bouw)
        self.inhoud.add_widget(self.teken_prompt)
        # DE ENIGE KNOP IN DIT TABBLAD
        self.inhoud.add_widget(NeonKnop('BOUW', self.bouw, hoogte=dp(68), grootte=dp(20)))
        self.inhoud.add_widget(NeonKnop('TEKENING OPSLAAN ALS JPEG', self.sla_jpeg_op, hoogte=dp(56), grootte=dp(15)))
        self.resultaat = ''
    def sla_jpeg_op(self, *a):
        # EERST naar Tekenen scherm bro: onzichtbare tekening kan Kivy niet fotograferen
        for scherm in self.app.sm.screens:
            if scherm.name == 'tekenen':
                if getattr(scherm, 'laatste_wat', 'tekening') == 'tekening':
                    self.zeg('Apstar AI: Eerst bouwen bro! Typ: teken een limousine in het groen, druk BOUW, wacht tot ik zeg Gebouwd, druk dan pas JPEG.')
                    return
                self.app.go('tekenen')
                def doe(dt):
                    pad, fout = sla_widget_jpeg_op(scherm.teken_veld, getattr(scherm, 'laatste_wat', 'tekening'))
                    if pad:
                        scherm.teken_veld.add_widget(Label(text='JPEG opgeslagen bro:\n' + pad, font_size=dp(13), color=NEON, halign='center', size_hint=(1, None), height=dp(64)))
                        self.zeg('Apstar AI: JPEG opgeslagen bro! ' + pad)
                    else:
                        scherm.teken_veld.add_widget(Label(text='FOUT jpeg: ' + str(fout), font_size=dp(13), color=(1,0.3,0.3,1), halign='center', size_hint=(1, None), height=dp(64)))
                        self.zeg('Apstar AI: FOUT jpeg opslaan: ' + str(fout))
                Clock.schedule_once(doe, 0.6)
                return
        self.zeg('Apstar AI: Nog geen tekening bro. Bouw eerst: teken een auto')
    def zeg(self, tekst):
        self.chat_label.text += '\n\n' + tekst
        Clock.schedule_once(lambda dt: setattr(self.chat_scroll, 'scroll_y', 0), 0.1)
    def bouw(self, *a):
        # 1 knop doet alles: lezen wat je typte -> teken / game bouwen -> .py bestand maken
        vraag = (self.teken_prompt.text or '').strip()
        if not vraag:
            self.zeg('Apstar AI: Typ eerst wat ik moet bouwen bro.')
            return
        self.zeg(f'Jij: {vraag}')
        self.zeg('Apstar AI: Oké bro, ik bouw hem... even wachten...')
        laag = vraag.lower()
        # SCOOTER GAME / GAME -> scooter scherm + .py game bestand (bestaande ScooterGame logica maakt het bestand)
        if 'scooter' in laag and ('game' in laag or 'spel' in laag or 'maak' in laag or 'bouw' in laag):
            def ga(dt):
                self.app.go('scooter')
                self.zeg('Apstar AI: Scooter game gemaakt! .py staat in Download: scooter_game.py - Tik op START GAME om te spelen!')
            Clock.schedule_once(ga, 0.5)
            return
        if 'game' in laag or 'spel' in laag:
            def ga2(dt):
                self.app.go('scooter')
                self.zeg('Apstar AI: Game gemaakt! Kijk bij Scooter Game.')
            Clock.schedule_once(ga2, 0.5)
            return
        # TEKENEN: haal wat er getekend moet worden uit je zin
        wat = laag.replace('teken', '').replace('bouw', '').replace('maak', '').replace('een', '').replace('een ', '').strip(' .!') or 'auto'
        if not heeft_ai_key(self.app):
            # Zonder AI key: lokale backup, werkt ALTIJD
            py_pad, turtle_code = maak_teken_py(wat)
            self.zeg(f'Apstar AI: Gebouwd! {wat} - .py bestand: {py_pad}')
            for s in self.app.sm.screens:
                if s.name == 'tekenen':
                    s.teken_ding(wat, py_pad)
            return
        # MET OpenAI: vraag OpenAI om turtle code voor die tekening
        def vraag_openai():
            prompt = f"Schrijf ALLEEN Python turtle code die een {wat} tekent. Geen uitleg, alleen code. Gebruik import turtle, kleur lime/groen op zwarte achtergrond, simpel en kort. Zet de code in een ```python blok."
            ant = ApstarAI_chat(self.app, prompt, self.app.checkpoint_tekst)
            def zet():
                code_tekst = ant
                if '```' in ant:
                    try:
                        code_tekst = ant.split('```')[1]
                        if code_tekst.strip().startswith('python'):
                            code_tekst = code_tekst.strip()[6:]
                    except:
                        pass
                code_tekst = code_tekst.strip()
                if 'import turtle' not in code_tekst and 'def ' not in code_tekst:
                    py_pad, turtle_code = maak_teken_py(wat)
                    self.zeg(f'Apstar AI: AI gaf geen code, backup gebruikt. {wat} - .py: {py_pad}')
                else:
                    try:
                        py_pad = f'/storage/emulated/0/Download/{wat.replace(" ", "_")}_openai.py'
                        with open(py_pad, 'w', encoding='utf-8') as f2:
                            f2.write(code_tekst)
                    except:
                        py_pad = f'{wat.replace(" ", "_")}_openai.py'
                        try:
                            with open(py_pad, 'w', encoding='utf-8') as f2:
                                f2.write(code_tekst)
                        except:
                            pass
                    self.zeg(f"Apstar AI: Gebouwd met {getattr(self.app,'laatste_ai','AI')}! {wat} - .py: {py_pad}")
                # ALTIJD tekenen bro, ook bij backup - anders blijft Tekenen leeg
                for scherm in self.app.sm.screens:
                    if scherm.name == 'tekenen':
                        scherm.teken_ding(wat, py_pad)
            Clock.schedule_once(lambda dt: zet(), 0)
        threading.Thread(target=vraag_openai, daemon=True).start()
    # Oude namen blijven werken, zodat niks anders in de app breekt
    def teken_met_openai(self, *a):
        self.bouw()
    def bouw_kies(self, wat):
        self.teken_prompt.text = wat
        self.bouw()

class Natekenen(Basis):
    # Na-tekenen + GELIJK .py maken + CHATTEN over wat er aan moet passen
    # Jij zegt: maak cirkel groter / groener / tekst anders -> Apstar AI past .py gelijk aan
    def __init__(self, app, **kw):
        super().__init__(app, 'natekenen', 'Na-tekenen van screenshot', **kw)
        scroll = ScrollView(size_hint=(1, 1))
        kol = BoxLayout(orientation='vertical', padding=dp(4), spacing=dp(12), size_hint=(1, None))
        kol.bind(minimum_height=kol.setter('height'))
        self.links = NeonBox(orientation='vertical', padding=dp(10), spacing=dp(6), size_hint=(1, None), height=dp(240))
        self.links.add_widget(Label(text='originele screenshot', font_size=dp(13), color=WIT, halign='center', size_hint=(1, None), height=dp(26)))
        self.links_label = Label(text='[ nog geen foto ]\nTik op Upload', font_size=dp(12), color=(0.09, 0.65, 0.29, 1), halign='center')
        self.links.add_widget(self.links_label)
        kol.add_widget(self.links)
        self.rechts = NeonBox(orientation='vertical', padding=dp(10), spacing=dp(6), size_hint=(1, None), height=dp(240))
        self.rechts.add_widget(Label(text='Apstar AI natekening', font_size=dp(13), color=WIT, halign='center', size_hint=(1, None), height=dp(26)))
        self.rechts_label = Label(text='[ Apstar AI tekening ]\n\n[ neon lijnen ]', font_size=dp(12), color=NEON, halign='center')
        self.rechts.add_widget(self.rechts_label)
        kol.add_widget(self.rechts)
        # .py status
        self.py_label = Label(text='.py: nog niks gemaakt. Upload + Laat Apstar AI na-tekenen.', font_size=dp(13), color=LICHT, halign='left', valign='top', size_hint=(1, None), height=dp(40))
        self.py_label.bind(width=lambda *a: setattr(self.py_label, 'text_size', (self.py_label.width, None)))
        self.py_label.bind(texture_size=lambda *a: setattr(self.py_label, 'height', self.py_label.texture_size[1] + dp(8)))
        kol.add_widget(self.py_label)
        # --- CHAT - overleggen wat hij aan moet passen ---
        kol.add_widget(Label(text='Overleg met Apstar AI wat hij aan moet passen:', font_size=dp(14), color=LICHT, halign='left', size_hint=(1, None), height=dp(24)))
        self.chat_scroll = ScrollView(size_hint=(1, None), height=dp(220))
        self.chat_label = Label(text='Apstar AI: Upload je screenshot, ik teken hem na EN ik maak er gelijk een .py van.\nDaarna zeg jij: maak cirkel groter / maak hem groener / maak tekst anders / maak lijn dikker - en ik pas die .py gelijk aan.', font_size=dp(14), color=LICHT, halign='left', valign='top', size_hint=(1, None))
        self.chat_label.bind(width=lambda *a: setattr(self.chat_label, 'text_size', (self.chat_label.width, None)))
        self.chat_label.bind(texture_size=lambda *a: setattr(self.chat_label, 'height', max(dp(220), self.chat_label.texture_size[1] + dp(10))))
        self.chat_scroll.add_widget(self.chat_label)
        kol.add_widget(self.chat_scroll)
        self.chat_input = TextInput(hint_text='Zeg tegen Apstar AI: maak cirkel groter / maak hem groener / maak lijn dikker...', font_size=dp(14), foreground_color=LICHT, background_color=(0.96, 0.99, 0.96, 1), background_normal='', background_active='', hint_text_color=(0.09, 0.65, 0.29, 1), size_hint=(1, None), height=dp(56), multiline=False, on_text_validate=self.stuur_chat)
        kol.add_widget(self.chat_input)
        kol.add_widget(NeonKnop('Verstuur naar Apstar AI', self.stuur_chat, hoogte=dp(56), grootte=dp(16)))
        scroll.add_widget(kol)
        self.inhoud.add_widget(scroll)
        knoppen = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(56))
        knoppen.add_widget(NeonKnop('Upload screenshot', self.upload, hoogte=dp(56), grootte=dp(13)))
        knoppen.add_widget(NeonKnop('Laat Apstar AI na-tekenen', self.nateken, hoogte=dp(56), grootte=dp(13)))
        self.inhoud.add_widget(knoppen)
        self.pad = None
        self.py_pad = None
        # Wat Apstar AI nu tekent - dit pas je aan via de chat
        self.params = {'cirkel': 150, 'dikte': 4, 'kleur': 'lime', 'tekst': 'Apstar AI', 'tekst_grootte': 30}
    def zeg(self, tekst):
        self.chat_label.text += '\n\n' + tekst
        Clock.schedule_once(lambda dt: setattr(self.chat_scroll, 'scroll_y', 0), 0.1)
    def upload(self):
        self.kies_foto(self.na_upload)
    def na_upload(self, pad):
        self.pad = pad
        self.links.clear_widgets()
        self.links.add_widget(Label(text='originele screenshot', font_size=dp(13), color=WIT, halign='center', size_hint=(1, None), height=dp(26)))
        self.links.add_widget(Image(source=pad, size_hint=(1, 1), allow_stretch=True, keep_ratio=True))
        self.rechts.clear_widgets()
        self.rechts.add_widget(Label(text='Apstar AI natekening', font_size=dp(13), color=WIT, halign='center', size_hint=(1, None), height=dp(26)))
        self.rechts.add_widget(Label(text='Klaar om na te tekenen\nTik op Laat Apstar AI\nna-tekenen', font_size=dp(12), color=NEON, halign='center'))
        self.zeg('Apstar AI: Screenshot binnen bro. Tik op Laat Apstar AI na-tekenen, dan maak ik er gelijk een .py van.')
    def maak_py(self):
        # GOED getekend: cirkel in het midden, tekst IN de cirkel, 2 regels, niks eroverheen
        p = self.params
        # tekst splitsen: "Apstar AI" -> regel 1 "Apstar AI", regel 2 "AI", anders past het nooit in de cirkel
        woorden = (p['tekst'] or 'Apstar AI').split()
        regel1 = woorden[0] if woorden else 'Apstar AI'
        regel2 = ' '.join(woorden[1:]) if len(woorden) > 1 else 'AI'
        # font kleiner als tekst lang is, anders loopt hij weer over de cirkel heen
        font = p['tekst_grootte']
        if len(p['tekst']) > 12:
            font = 18
        elif len(p['tekst']) > 8:
            font = 22
        code = f"""# Natekening - gemaakt door Apstar AI - GOED GETEKEND
# Van screenshot: {self.pad or 'geen screenshot'}
# Cirkel in het midden, tekst IN de cirkel, 2 regels
import turtle
screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor('black')
screen.title('Apstar AI Natekening')
t = turtle.Turtle()
t.hideturtle()
t.speed(3)
t.pensize({p['dikte']})
t.color('{p['kleur']}')
# Cirkel 1 - midden is (0,0), dus start onderaan de cirkel
t.penup(); t.goto(0, -{p['cirkel']}); t.pendown()
t.circle({p['cirkel']})
# Cirkel 2 - net iets groter, voor die neon-glow
t.penup(); t.goto(0, -{p['cirkel']+10}); t.pendown()
t.circle({p['cirkel']+10})
# Tekst IN de cirkel - 2 regels, in het midden
t.penup(); t.goto(0, 30); t.pendown()
t.write('{regel1}', align='center', font=('Arial', {font}, 'bold'))
t.penup(); t.goto(0, -30); t.pendown()
t.write('{regel2}', align='center', font=('Arial', {font}, 'bold'))
t.hideturtle()
turtle.done()
print('Apstar AI heeft hem goed nage-tekend!')
"""
        for pad in ['/storage/emulated/0/Download/', './', '/storage/emulated/0/']:
            try:
                vol = pad + 'natekening_ApstarAI747.py'
                with open(vol, 'w', encoding='utf-8') as f2:
                    f2.write(code)
                self.py_pad = vol
                return vol, code
            except:
                continue
        self.py_pad = 'natekening_ApstarAI747.py'
        return self.py_pad, code
    def nateken(self):
        if not self.pad:
            self.rechts.clear_widgets()
            self.rechts.add_widget(Label(text='Apstar AI natekening', font_size=dp(13), color=WIT, halign='center', size_hint=(1, None), height=dp(26)))
            self.rechts.add_widget(Label(text='Upload eerst een\nscreenshot bro', font_size=dp(12), color=NEON, halign='center'))
            self.zeg('Apstar AI: Upload eerst een screenshot bro.')
            return
        vol, code = self.maak_py()
        self.rechts.clear_widgets()
        self.rechts.add_widget(Label(text='Apstar AI natekening', font_size=dp(13), color=WIT, halign='center', size_hint=(1, None), height=dp(26)))
        self.rechts.add_widget(Image(source=self.pad, size_hint=(1, 1), allow_stretch=True, keep_ratio=True))
        self.rechts.add_widget(Label(text='Apstar AI heeft hem nage-tekend', font_size=dp(11), color=NEON, halign='center', size_hint=(1, None), height=dp(24)))
        self.py_label.text = f'.py gemaakt bro: {vol}\nCirkel: {self.params["cirkel"]} | Dikte: {self.params["dikte"]} | Kleur: {self.params["kleur"]} | Tekst: {self.params["tekst"]}\nZeg in de chat wat ik aan moet passen en ik maak hem opnieuw.'
        self.zeg(f'Apstar AI: Klaar bro! Ik heb hem nage-tekend EN er gelijk een .py van gemaakt: {vol}. Zeg maar wat ik aan moet passen - groter, groener, dikker, tekst anders - en ik maak die .py gelijk opnieuw.')
    def stuur_chat(self, *a):
        vraag = (self.chat_input.text or '').strip()
        if not vraag:
            return
        self.chat_input.text = ''
        self.zeg(f'Jij: {vraag}')
        if not self.pad:
            self.zeg('Apstar AI: Upload eerst je screenshot bro, dan teken ik hem na en maak ik die .py.')
            return
        laag = vraag.lower()
        veranderd = []
        # Overleg: Apstar AI snapt je aanpassing en past .py gelijk aan
        if 'groter' in laag or 'groter' in laag or 'bigger' in laag:
            self.params['cirkel'] = min(250, self.params['cirkel'] + 40)
            self.params['tekst_grootte'] = min(50, self.params['tekst_grootte'] + 6)
            veranderd.append(f'cirkel groter gemaakt: {self.params["cirkel"]}')
        if 'kleiner' in laag or 'smaller' in laag:
            self.params['cirkel'] = max(60, self.params['cirkel'] - 40)
            self.params['tekst_grootte'] = max(14, self.params['tekst_grootte'] - 6)
            veranderd.append(f'cirkel kleiner gemaakt: {self.params["cirkel"]}')
        if 'dikker' in laag or 'dikkere' in laag:
            self.params['dikte'] = min(12, self.params['dikte'] + 2)
            veranderd.append(f'lijn dikker gemaakt: {self.params["dikte"]}')
        if 'dunner' in laag or 'dun' in laag:
            self.params['dikte'] = max(1, self.params['dikte'] - 1)
            veranderd.append(f'lijn dunner gemaakt: {self.params["dikte"]}')
        if 'groen' in laag or 'lime' in laag:
            self.params['kleur'] = 'lime'
            veranderd.append('kleur op lime-groen gezet')
        if 'rood' in laag or 'red' in laag:
            self.params['kleur'] = 'red'
            veranderd.append('kleur op rood gezet')
        if 'blauw' in laag or 'blue' in laag:
            self.params['kleur'] = 'cyan'
            veranderd.append('kleur op blauw / cyan gezet')
        if 'geel' in laag or 'yellow' in laag:
            self.params['kleur'] = 'yellow'
            veranderd.append('kleur op geel gezet')
        # Tekst aanpassen: "tekst moet X zijn" of "zet er X in"
        if 'tekst' in laag:
            # Pak wat er na "tekst" staat als nieuwe tekst, als het geen aanpassingswoord is
            for woord in ['tekst moet', 'tekst is', 'zet er', 'maak tekst', 'tekst:']:
                if woord in laag:
                    try:
                        nieuw = vraag.lower().split(woord)[-1].strip(' .!').strip()
                        if nieuw and len(nieuw) < 30 and nieuw not in ['groter', 'kleiner', 'anders']:
                            self.params['tekst'] = nieuw
                            veranderd.append(f'tekst veranderd naar: {nieuw}')
                    except:
                        pass
        if veranderd:
            vol, code = self.maak_py()
            self.py_label.text = f'.py BIJGEWERKT bro: {vol}\n' + ' | '.join(veranderd) + f'\nNu: Cirkel {self.params["cirkel"]} | Dikte {self.params["dikte"]} | Kleur {self.params["kleur"]} | Tekst {self.params["tekst"]}'
            self.zeg('Apstar AI: Goed bro, gedaan: ' + ', '.join(veranderd) + f'. Ik heb die .py gelijk opnieuw gemaakt: {vol}. Open die .py en hij tekent hem nu zo. Wil je nog wat aanpassen?')
        else:
            # Geen concrete aanpassing herkend -> vraag via OpenAI, net zoals wij overleggen
            self.zeg('Apstar AI: Even meedenken bro...')
            if not heeft_ai_key(self.app):
                self.zeg('Apstar AI: Ik snap je bro, maar zeg het even zo: groter / kleiner / dikker / dunner / groener / rood / blauw / tekst moet X zijn. Dan pas ik die .py gelijk aan. Bijv: maak cirkel groter.')
                return
            def vraag_openai():
                prompt = f"Je bent Apstar AI. De bro zegt over zijn natekening: {vraag}. Huidige tekening: cirkel {self.params['cirkel']}, dikte {self.params['dikte']}, kleur {self.params['kleur']}, tekst {self.params['tekst']}. Zeg in Nederlands, als bro, kort: wat je gaat aanpassen en waarom. Zeg GEEN code, alleen wat je aanpast."
                ant = ApstarAI_chat(self.app, prompt, self.app.checkpoint_tekst)
                Clock.schedule_once(lambda dt: self.zeg('Apstar AI: ' + ant + ' Zeg het even zo: groter / kleiner / dikker / groener / tekst moet X, dan pas ik die .py gelijk aan.'), 0)
            threading.Thread(target=vraag_openai, daemon=True).start()


class ScooterGame(Basis):
    def __init__(self, app, **kw):
        super().__init__(app, 'scooter', 'Scooter Game - Bergen op Zoom', **kw)
        self.score = 0
        self.scooter_x = 0.5  # 0=links, 1=rechts
        self.game_loopt = False
        # Score boven
        self.score_label = Label(text='Score: 0  |  Munten: 0', font_size=dp(16), bold=True, color=NEON, size_hint=(1, None), height=dp(30), halign='center')
        self.inhoud.add_widget(self.score_label)
        # Weg - hier rijdt je scooter
        self.weg = NeonBox(orientation='vertical', padding=dp(10), size_hint=(1, 1))
        self.weg_label = Label(text='🛵\n\nTik LINKS of RECHTS\nom te sturen\n\nOntwijk auto\'s!\nPak munten!', font_size=dp(16), color=WIT, halign='center', valign='middle', size_hint=(1, 1))
        self.weg.add_widget(self.weg_label)
        self.inhoud.add_widget(self.weg)
        # Stuur knoppen
        stuur = BoxLayout(orientation='horizontal', spacing=dp(10), size_hint=(1, None), height=dp(60))
        stuur.add_widget(NeonKnop('◀  LINKS', self.links, hoogte=dp(60), grootte=dp(16)))
        stuur.add_widget(NeonKnop('START GAME', self.start, hoogte=dp(60), grootte=dp(15)))
        stuur.add_widget(NeonKnop('RECHTS  ▶', self.rechts, hoogte=dp(60), grootte=dp(16)))
        self.inhoud.add_widget(stuur)
        self.inhoud.add_widget(NeonKnop('Maak nieuwe scooter game met AI', self.maak_nieuwe, hoogte=dp(52), grootte=dp(13)))
    def links(self):
        self.scooter_x = max(0.1, self.scooter_x - 0.2)
        self.update_weg()
    def rechts(self):
        self.scooter_x = min(0.9, self.scooter_x + 0.2)
        self.update_weg()
    def update_weg(self):
        pos = 'LINKS' if self.scooter_x < 0.4 else ('MIDDEN' if self.scooter_x < 0.6 else 'RECHTS')
        self.weg_label.text = f'🛵 SCOOTER - {pos}\n\nScore: {self.score}\n\nRijd door Bergen op Zoom!\nOntwijk auto\'s, pak munten!'
    def start(self):
        if self.game_loopt:
            return
        self.game_loopt = True
        self.score = 0
        self.score_label.text = 'Score: 0  |  Munten: 0'
        self.weg_label.text = '🛵 GAME GESTART!\n\nStuur met LINKS / RECHTS!\nJe rijdt nu door Bergen op Zoom!'
        # Elke seconde +10 score, alsof je rijdt
        Clock.schedule_interval(self.tick, 1.0)
    def tick(self, dt):
        if not self.game_loopt:
            return False
        self.score += 10
        # Af en toe een munt
        import random
        munt = '  🪙 MUNT! +20' if random.random() < 0.4 else ''
        if munt:
            self.score += 20
        self.score_label.text = f'Score: {self.score}  |  Munten: {self.score//50}'
        self.weg_label.text = f'🛵 Rijden...\n\nScore: {self.score}{munt}\n\nBergen op Zoom - Markt\nPas op! Auto komt eraan!'
        if self.score >= 200:
            self.game_loopt = False
            self.weg_label.text = f'🏆 GEWONNEN BRO!\n\nScore: {self.score}\nJe hebt Bergen op Zoom\ndoorkruist op je scooter!'
            return False
        return True
    def maak_nieuwe(self):
        # Maak een .py bestand voor een scooter game met OpenAI/backup
        py_pad, turtle_code = maak_teken_py('scooter game')
        # Maak echt scooter game code
        game_code = """# Scooter Game - Bergen op Zoom - gemaakt door Apstar AI
# Draait op PC met pygame, en in de app met Kivy
# Stuur met LINKS / RECHTS, ontwijk auto's, pak munten!

print('🛵 Scooter Game - Bergen op Zoom gestart!')
print('Stuur met LINKS / RECHTS')
score = 0
for ronde in range(1, 11):
    score += 10
    print(f'Ronde {ronde} - Score: {score} - Je rijdt door Bergen op Zoom...')
    if ronde % 3 == 0:
        score += 20
        print('🪙 MUNT gepakt! +20')
print(f'🏆 GEWONNEN! Eindscore: {score}')
print('Gemaakt door Apstar AI')
"""
        try:
            with open('/storage/emulated/0/Download/scooter_game.py', 'w', encoding='utf-8') as f2:
                f2.write(game_code)
            pad = '/storage/emulated/0/Download/scooter_game.py'
        except:
            with open('scooter_game.py', 'w', encoding='utf-8') as f2:
                f2.write(game_code)
            pad = 'scooter_game.py'
        self.result_tekst = pad
        self.weg_label.text = f'🛵 Nieuwe scooter game gemaakt!\n\n.py bestand: {pad}\n\nTik op START GAME om te spelen!'


class Projecten(Basis):
    def __init__(self, app, **kw):
        super().__init__(app, 'projecten', 'Projecten', **kw)
        self.inhoud.add_widget(NeonKnop('Drone game - Bergen op Zoom', lambda: app.go('tekenen'), hoogte=dp(60)))
        self.inhoud.add_widget(NeonKnop('747 Games - 747 games', lambda: app.go('python'), hoogte=dp(60)))
        self.inhoud.add_widget(NeonKnop('Villa Bangladesh - autoclaven', lambda: app.go('tekenen'), hoogte=dp(60)))
        self.inhoud.add_widget(Label(size_hint=(1, 1)))

class Instellingen(Basis):
    def __init__(self, app, **kw):
        super().__init__(app, 'instellingen', 'Instellingen', scroll=True, **kw)
        # 1. OPENAI + GROQ IN EEN BLOK - zelfde plek testen bro
        key_box = NeonBox(orientation='vertical', padding=dp(14), spacing=dp(10), size_hint=(1, None), height=dp(430))
        key_box.add_widget(Label(text='1. OpenAI + Groq + Meta AI Keys', font_size=dp(16), bold=True, color=LICHT, halign='left', size_hint=(1, None), height=dp(26)))
        key_box.add_widget(Label(text='OpenAI key (sk-...)', font_size=dp(13), color=NEON, halign='left', size_hint=(1, None), height=dp(20)))
        self.key_veld = TextInput(hint_text='Plak hier je OpenAI key... sk-...', font_size=dp(14), foreground_color=LICHT, background_color=(0.96, 0.99, 0.96, 1), background_normal='', background_active='', hint_text_color=(0.09, 0.65, 0.29, 1), size_hint=(1, None), height=dp(48), multiline=False, password=False)
        if app.openai_key:
            self.key_veld.text = app.openai_key
        key_box.add_widget(self.key_veld)
        key_box.add_widget(Label(text='Groq key (gsk_...)', font_size=dp(13), color=NEON, halign='left', size_hint=(1, None), height=dp(20)))
        self.groq_veld = TextInput(hint_text='Plak hier je Groq key... gsk_...', font_size=dp(14), foreground_color=LICHT, background_color=(0.96, 0.99, 0.96, 1), background_normal='', background_active='', hint_text_color=(0.09, 0.65, 0.29, 1), size_hint=(1, None), height=dp(48), multiline=False, password=False)
        if getattr(app, 'groq_key', ''):
            self.groq_veld.text = app.groq_key
        key_box.add_widget(self.groq_veld)
        key_box.add_widget(Label(text='Meta AI key (LLM_...)', font_size=dp(13), color=NEON, halign='left', size_hint=(1, None), height=dp(20)))
        self.meta_veld = TextInput(hint_text='Plak hier je Meta AI key... LLM_...', font_size=dp(14), foreground_color=LICHT, background_color=(0.96, 0.99, 0.96, 1), background_normal='', background_active='', hint_text_color=(0.09, 0.65, 0.29, 1), size_hint=(1, None), height=dp(48), multiline=False, password=False)
        if getattr(app, 'meta_key', ''):
            self.meta_veld.text = app.meta_key
        key_box.add_widget(self.meta_veld)
        # EEN status plek voor allebei
        self.status = Label(text='Plak je keys en test ze hieronder', font_size=dp(12), color=(0.1, 0.5, 0.25, 1), halign='left', valign='middle', size_hint=(1, None), height=dp(52))
        self.status.bind(width=lambda *a: setattr(self.status, 'text_size', (self.status.width, None)))
        key_box.add_widget(self.status)
        self.groq_status = self.status
        self.inhoud.add_widget(key_box)
        self.inhoud.add_widget(NeonKnop('PLAK KEY uit klipbord', self.plak_key, hoogte=dp(60), grootte=dp(16)))
        self.inhoud.add_widget(NeonKnop('KEY TYPEN / PLAKKEN', self.key_popup, hoogte=dp(60), grootte=dp(16)))
        # Testen op DEZELFDE plek: naast elkaar
        test_rij = BoxLayout(orientation='horizontal', spacing=dp(8), size_hint=(1, None), height=dp(56))
        test_rij.add_widget(NeonKnop('Test OpenAI', self.test_key, hoogte=dp(56), grootte=dp(14)))
        test_rij.add_widget(NeonKnop('Test Groq', self.test_groq, hoogte=dp(56), grootte=dp(14)))
        test_rij.add_widget(NeonKnop('Test Meta', self.test_meta, hoogte=dp(56), grootte=dp(14)))
        self.inhoud.add_widget(test_rij)
        self.inhoud.add_widget(NeonKnop('Opslaan alle keys', self.opslaan_allebei, hoogte=dp(56), grootte=dp(15)))
        uit_rij = BoxLayout(orientation='horizontal', spacing=dp(8), size_hint=(1, None), height=dp(52))
        uit_rij.add_widget(NeonKnop('OpenAI UIT', lambda: self.key_uit('openai'), hoogte=dp(52), grootte=dp(13)))
        uit_rij.add_widget(NeonKnop('Groq UIT', lambda: self.key_uit('groq'), hoogte=dp(52), grootte=dp(13)))
        uit_rij.add_widget(NeonKnop('Meta UIT', lambda: self.key_uit('meta'), hoogte=dp(52), grootte=dp(13)))
        self.inhoud.add_widget(uit_rij)
        # 2. WELKE AI PRAAT?
        self.keuze_label = Label(text='', font_size=dp(14), bold=True, color=NEON, halign='center', valign='middle', size_hint=(1, None), height=dp(44))
        self.keuze_label.bind(width=lambda *a: setattr(self.keuze_label, 'text_size', (self.keuze_label.width, None)))
        self.inhoud.add_widget(self.keuze_label)
        self._zet_keuze_label()
        keuze_rij = BoxLayout(orientation='horizontal', spacing=dp(8), size_hint=(1, None), height=dp(56))
        keuze_rij.add_widget(NeonKnop('OpenAI', lambda: self.kies_ai('openai'), hoogte=dp(56), grootte=dp(14)))
        keuze_rij.add_widget(NeonKnop('Groq', lambda: self.kies_ai('groq'), hoogte=dp(56), grootte=dp(14)))
        keuze_rij.add_widget(NeonKnop('Meta', lambda: self.kies_ai('meta'), hoogte=dp(56), grootte=dp(14)))
        keuze_rij.add_widget(NeonKnop('ALLE', lambda: self.kies_ai('beide'), hoogte=dp(56), grootte=dp(14)))
        self.inhoud.add_widget(keuze_rij)
        # 3. CHECKPOINT
        check_box = NeonBox(orientation='vertical', padding=dp(14), spacing=dp(8), size_hint=(1, None), height=dp(110))
        check_box.add_widget(Label(text='3. Apstar AI Checkpoint - connect', font_size=dp(16), bold=True, color=LICHT, halign='left', size_hint=(1, None), height=dp(26)))
        self.check_status = Label(text='Nog geen checkpoint verbonden', font_size=dp(12), color=(0.1, 0.5, 0.25, 1), halign='left', size_hint=(1, None), height=dp(40))
        if app.checkpoint_tekst:
            self.check_status.text = 'Checkpoint verbonden: ' + app.checkpoint_pad[:50]
            self.check_status.color = NEON
        check_box.add_widget(self.check_status)
        self.inhoud.add_widget(check_box)
        self.inhoud.add_widget(NeonKnop('Apstar AI Checkpoint - connect', self.kies_checkpoint, hoogte=dp(56), grootte=dp(14)))
        self.inhoud.add_widget(NeonKnop('Mic - aan / uit', lambda: app.say('Mic'), hoogte=dp(56)))
    def plak_key(self):
        # PLAKKEN bro: kopieer je key ergens, druk hier, hij zet hem zelf in het goede vakje
        try:
            tekst = Clipboard.paste() or ''
        except Exception as e:
            tekst = ''
        key = tekst.strip().replace(' ','').replace('\n','').replace('\r','')
        # Als er meer tekst omheen staat, vis de key eruit
        for prefix, veld, naam in [('gsk_', self.groq_veld, 'Groq'), ('LLM_', self.meta_veld, 'Meta AI'), ('sk-', self.key_veld, 'OpenAI')]:
            if prefix in key:
                key = key[key.index(prefix):]
                veld.text = key
                self.status.text = naam + ' key geplakt bro! Druk nu Opslaan alle keys of Test ' + naam
                self.status.color = NEON
                return
        if not key:
            self.status.text = 'Klipbord is leeg bro. Kopieer eerst je key (lang indrukken > Kopieren), kom terug en druk PLAK KEY'
        else:
            self.status.text = 'Dit is geen key bro: ' + key[:40] + '... Key moet beginnen met sk- of gsk_ of LLM_'
        self.status.color = (1, 0.3, 0.3, 1)
    def key_popup(self):
        # Popup BUITEN de scroll: hier kan je altijd typen en plakken bro
        box = BoxLayout(orientation='vertical', spacing=dp(10), padding=dp(12))
        box.add_widget(Label(text='Typ of plak hier je key\nsk- = OpenAI / gsk_ = Groq / LLM_ = Meta', font_size=dp(14), bold=True, color=NEON, halign='center', size_hint=(1, None), height=dp(52)))
        veld = TextInput(hint_text='Key hier...', font_size=dp(16), foreground_color=LICHT, background_color=(0.96, 0.99, 0.96, 1), background_normal='', background_active='', hint_text_color=(0.09,0.65,0.29,0.6), size_hint=(1, None), height=dp(64), multiline=False)
        box.add_widget(veld)
        popup = Popup(title='Key invoeren', content=box, size_hint=(0.95, 0.55), background_color=(1,1,1,1), title_color=NEON, auto_dismiss=False)
        def plak(*a):
            try: veld.text = (Clipboard.paste() or '').strip()
            except Exception: pass
            veld.focus = True
        def klaar(*a):
            key = veld.text.strip().replace(' ','').replace('\n','')
            for prefix, doel, naam in [('gsk_', self.groq_veld, 'Groq'), ('LLM_', self.meta_veld, 'Meta AI'), ('sk-', self.key_veld, 'OpenAI')]:
                if prefix in key:
                    doel.text = key[key.index(prefix):]
                    self.status.text = naam + ' key staat erin bro! Druk Opslaan alle keys of Test ' + naam
                    self.status.color = NEON
                    popup.dismiss(); return
            veld.hint_text = 'FOUT bro: key moet beginnen met sk- of gsk_ of LLM_'
            veld.text = ''
        rij = BoxLayout(orientation='horizontal', spacing=dp(8), size_hint=(1, None), height=dp(56))
        rij.add_widget(NeonKnop('PLAK', plak, hoogte=dp(56), grootte=dp(15)))
        rij.add_widget(NeonKnop('KLAAR', klaar, hoogte=dp(56), grootte=dp(15)))
        rij.add_widget(NeonKnop('X', lambda: popup.dismiss(), hoogte=dp(56), grootte=dp(15)))
        box.add_widget(rij)
        popup.open()
        Clock.schedule_once(lambda dt: setattr(veld, 'focus', True), 0.3)
    def key_uit(self, welke):
        # Key helemaal UIT zetten + wissen bro
        velden = {'openai': (self.key_veld, 'OpenAI'), 'groq': (self.groq_veld, 'Groq'), 'meta': (self.meta_veld, 'Meta AI')}
        veld, naam = velden[welke]
        veld.text = ''
        setattr(self.app, welke + '_key', '')
        self.app.sla_op()
        self.status.text = naam + ' staat UIT en is gewist bro'
        self.status.color = NEON
    def opslaan_allebei(self):
        ok = []
        k1 = self.key_veld.text.strip().replace(' ','').replace('\n','')
        k2 = self.groq_veld.text.strip().replace(' ','').replace('\n','')
        if k1.startswith('sk-'):
            self.app.openai_key = k1; ok.append('OpenAI')
        elif k1:
            self.status.text = 'OpenAI key moet met sk- beginnen bro'; self.status.color = (1,0.3,0.3,1); return
        else:
            self.app.openai_key = ''
        if k2.startswith('gsk_'):
            self.app.groq_key = k2; ok.append('Groq')
        elif k2:
            self.status.text = 'Groq key moet met gsk_ beginnen bro'; self.status.color = (1,0.3,0.3,1); return
        else:
            self.app.groq_key = ''
        k3 = self.meta_veld.text.strip().replace(' ','').replace('\n','')
        if k3.startswith('LLM_'):
            self.app.meta_key = k3; ok.append('Meta AI')
        elif k3:
            self.status.text = 'Meta AI key moet met LLM_ beginnen bro'; self.status.color = (1,0.3,0.3,1); return
        else:
            self.app.meta_key = ''
        if not ok:
            self.app.sla_op()
            self.status.text = 'Alle keys staan UIT bro'; self.status.color = NEON; return
        self.app.sla_op()
        self.status.text = ' + '.join(ok) + ' key opgeslagen + onthouden'
        self.status.color = NEON
    def opslaan(self):
        key = self.key_veld.text.strip().replace(' ','').replace('\n','')
        if not key.startswith('sk-'):
            self.status.text = 'Key moet met sk- beginnen bro'
            self.status.color = (1, 0.3, 0.3, 1)
            return
        self.app.openai_key = key
        self.app.sla_op()
        self.key_veld.text = key
        self.status.text = 'OpenAI key opgeslagen + onthouden'
        self.status.color = NEON
    def test_key(self):
        key = self.key_veld.text.strip().replace(' ','').replace('\n','')
        if not key.startswith('sk-'):
            self.status.text = 'Plak eerst een key die met sk- begint'
            self.status.color = (1, 0.3, 0.3, 1)
            return
        self.status.text = 'Testen... even wachten...'
        self.status.color = LICHT
        def doe_test():
            ant = openai_chat_met_checkpoint(key, "Zeg alleen: hallo bro, je key werkt", self.app.checkpoint_tekst)
            def zet():
                if ant.startswith('FOUT'):
                    self.status.text = ant[:120]
                    self.status.color = (1, 0.3, 0.3, 1)
                else:
                    self.app.openai_key = key
                    self.app.sla_op()
                    self.status.text = 'YES bro! OpenAI + Checkpoint werken! ' + ant[:60]
                    self.status.color = NEON
            Clock.schedule_once(lambda dt: zet(), 0)
        threading.Thread(target=doe_test, daemon=True).start()
    def _zet_keuze_label(self):
        namen = {'openai':'OpenAI','groq':'Groq','meta':'Meta AI','beide':'ALLE 3\nOpenAI eerst, dan Groq, dan Meta'}
        self.keuze_label.text = 'AI die praat: ' + namen.get(getattr(self.app,'ai_keuze','beide'),'ALLEBEI')
    def kies_ai(self, keuze):
        self.app.ai_keuze = keuze
        self.app.sla_op()
        self._zet_keuze_label()
    def opslaan_groq(self):
        key = self.groq_veld.text.strip().replace(' ','').replace('\n','')
        if not key.startswith('gsk_'):
            self.groq_status.text = 'Groq key moet met gsk_ beginnen bro'
            self.groq_status.color = (1, 0.3, 0.3, 1)
            return
        self.app.groq_key = key
        self.app.sla_op()
        self.groq_status.text = 'Groq key opgeslagen + onthouden'
        self.groq_status.color = NEON
    def test_groq(self):
        key = self.groq_veld.text.strip().replace(' ','').replace('\n','')
        if not key.startswith('gsk_'):
            self.groq_status.text = 'Plak eerst een key die met gsk_ begint'
            self.groq_status.color = (1, 0.3, 0.3, 1)
            return
        self.groq_status.text = 'Testen... even wachten...'
        self.groq_status.color = LICHT
        def doe_test():
            ant = groq_chat_met_checkpoint(key, "Zeg alleen: hallo bro, je key werkt", self.app.checkpoint_tekst)
            def zet():
                if ant.startswith('FOUT'):
                    self.groq_status.text = ant[:120]
                    self.groq_status.color = (1, 0.3, 0.3, 1)
                else:
                    self.app.groq_key = key
                    self.app.sla_op()
                    self.groq_status.text = 'YES bro! Groq + Checkpoint werken! ' + ant[:60]
                    self.groq_status.color = NEON
            Clock.schedule_once(lambda dt: zet(), 0)
        threading.Thread(target=doe_test, daemon=True).start()
    def test_meta(self):
        key = self.meta_veld.text.strip().replace(' ','').replace('\n','')
        if not key.startswith('LLM_'):
            self.status.text = 'Plak eerst een Meta key die met LLM_ begint'; self.status.color = (1,0.3,0.3,1); return
        self.status.text = 'Meta testen... even wachten...'; self.status.color = LICHT
        def doe_test():
            ant = meta_chat_met_checkpoint(key, "Zeg alleen: hallo bro, je key werkt", self.app.checkpoint_tekst)
            def zet():
                if ant.startswith('FOUT'):
                    self.status.text = ant[:160]; self.status.color = (1,0.3,0.3,1)
                else:
                    self.app.meta_key = key; self.app.sla_op()
                    self.status.text = 'YES bro! Meta AI + Checkpoint werken! ' + ant[:60]; self.status.color = NEON
            Clock.schedule_once(lambda dt: zet(), 0)
        threading.Thread(target=doe_test, daemon=True).start()
    def kies_checkpoint(self):
        # Kies je checkpoint file: .txt / .json / .md
        self.kies_bestand(self.na_checkpoint, ['*.txt', '*.TXT', '*.json', '*.JSON', '*.md', '*.MD', '*.text'])
    def na_checkpoint(self, pad):
        try:
            with open(pad, 'r', encoding='utf-8', errors='ignore') as f:
                tekst = f.read()
            # Als het een .json checkpoint is, pak de tekst eruit
            if pad.endswith('.json'):
                try:
                    data = json.loads(tekst)
                    tekst = json.dumps(data, ensure_ascii=False)
                except:
                    pass
            self.app.checkpoint_tekst = tekst
            self.app.checkpoint_pad = pad
            self.app.sla_op()
            naam = os.path.basename(pad)
            self.check_status.text = f'VERBONDEN: {naam} - {len(tekst)} tekens\nNu verbonden met OpenAI + Groq + Meta!'
            self.check_status.color = NEON
        except Exception as e:
            self.check_status.text = f'FOUT checkpoint: {str(e)[:100]}'
            self.check_status.color = (1, 0.3, 0.3, 1)

def _ApstarAI_settings_pad():
    # Vaste plek bro: Download op telefoon, anders naast de .py
    if os.path.isdir('/storage/emulated/0/Download'):
        return '/storage/emulated/0/Download/ApstarAI_settings.json'
    try:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ApstarAI_settings.json')
    except Exception:
        return 'ApstarAI_settings.json'


class Splash(Screen):
    # opstarten bro: heel scherm wit, ster langzaam naar voren
    def __init__(self, app, **kw):
        super().__init__(name='splash', **kw)
        self.app = app
        with self.canvas.before:
            Color(1, 1, 1, 1)
            self._bg = Rectangle(pos=self.pos, size=self.size)
        self.bind(pos=self._zet_bg, size=self._zet_bg)
        import base64 as _b64
        logo_bestand = os.path.join(getattr(app, 'user_data_dir', '.'), 'ApstarAI_ster_logo.png')
        try:
            with open(logo_bestand, 'wb') as _f: _f.write(_b64.b64decode(LOGO_B64))
        except Exception:
            pass
        layout = FloatLayout()
        self.ster = Image(source=logo_bestand, size_hint=(None, None), size=(dp(40), dp(40)),
                          pos_hint={'center_x': 0.5, 'center_y': 0.55}, allow_stretch=True, keep_ratio=True)
        layout.add_widget(self.ster)
        layout.add_widget(Label(text='Apstar AI', font_size=dp(30), bold=True, color=NEON,
                                size_hint=(1, None), height=dp(50), pos_hint={'center_x': 0.5, 'center_y': 0.22}))
        self.add_widget(layout)
    def _zet_bg(self, *a):
        self._bg.pos = self.pos; self._bg.size = self.size
    def on_enter(self):
        # langzaam naar voren bro: klein -> groot in 2.5 seconde
        anim = Animation(size=(dp(320), dp(320)), duration=2.5, t='out_cubic')
        anim.bind(on_complete=lambda *a: Clock.schedule_once(lambda dt: self.app.go('home'), 0.4))
        anim.start(self.ster)

class ApstarAI747App(App):
    def __init__(self, **kw):
        super().__init__(**kw)
        self.openai_key = ''
        self.groq_key = ''
        self.meta_key = ''
        self.laatste_tekening = ''
        self.laatste_tekening_py = ''
        self.ai_keuze = 'beide'  # openai / groq / beide
        self.checkpoint_tekst = ''  # hier komt je training in
        self.checkpoint_pad = ''
        # FIX: key + checkpoint onthouden, anders ben je ze na elke restart kwijt
        try:
            with open(_ApstarAI_settings_pad(), 'r', encoding='utf-8') as f:
                d = json.load(f)
            self.openai_key = d.get('openai_key', '') or (d.get('key','') if str(d.get('key','')).startswith('sk-') else '')
            self.groq_key = d.get('groq_key', '') or (d.get('key','') if str(d.get('key','')).startswith('gsk_') else '')
            self.meta_key = d.get('meta_key', '') or ''
            self.laatste_tekening = d.get('laatste_tekening', '') or ''
            self.laatste_tekening_py = d.get('laatste_tekening_py', '') or ''
            self.ai_keuze = d.get('ai_keuze', 'beide') or 'beide'
            self.checkpoint_pad = d.get('checkpoint_pad', '') or ''
            if self.checkpoint_pad and os.path.exists(self.checkpoint_pad):
                with open(self.checkpoint_pad, 'r', encoding='utf-8', errors='ignore') as f2:
                    self.checkpoint_tekst = f2.read()
        except Exception:
            pass
    def sla_op(self):
        try:
            with open(_ApstarAI_settings_pad(), 'w', encoding='utf-8') as f:
                json.dump({'openai_key': self.openai_key, 'groq_key': self.groq_key, 'meta_key': self.meta_key, 'ai_keuze': self.ai_keuze, 'checkpoint_pad': self.checkpoint_pad, 'laatste_tekening': getattr(self,'laatste_tekening',''), 'laatste_tekening_py': getattr(self,'laatste_tekening_py','')}, f)
        except Exception:
            pass
    def build(self):
        sm = ScreenManager(transition=FadeTransition(duration=0.4))
        sm.add_widget(Splash(self))
        sm.add_widget(Home(self))
        sm.add_widget(Berichten(self))
        sm.add_widget(Chat(self))
        sm.add_widget(Tekenen(self))
        sm.add_widget(ScreenshotScherm(self))
        sm.add_widget(PythonScherm(self))
        sm.add_widget(Natekenen(self))
        sm.add_widget(ScooterGame(self))
        sm.add_widget(Projecten(self))
        sm.add_widget(Instellingen(self))
        self.sm = sm
        sm.current = 'splash'
        return sm
    def go(self, scherm):
        self.sm.current = scherm
    def say(self, msg):
        print(f'Apstar AI: {msg}')

if __name__ == '__main__':
    ApstarAI747App().run()
