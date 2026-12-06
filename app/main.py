import os, sqlite3, uuid
from datetime import datetime, timezone
from pathlib import Path
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

DB = os.getenv('DATABASE_PATH', 'data/queue.db')
Path(DB).parent.mkdir(parents=True, exist_ok=True)
Path('outputs').mkdir(exist_ok=True)
app = FastAPI(title='AISongMeda4 Autopilot')
app.mount('/outputs', StaticFiles(directory='outputs'), name='outputs')

def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    con.execute('''CREATE TABLE IF NOT EXISTS videos (
        id TEXT PRIMARY KEY, title TEXT NOT NULL, script TEXT NOT NULL,
        kind TEXT NOT NULL, status TEXT NOT NULL, created_at TEXT NOT NULL,
        output TEXT)''')
    con.commit()
    return con

def page(body):
    return HTMLResponse(f'''<!doctype html><html lang="id"><meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1"><title>AISongMeda4</title>
    <style>body{{font:16px system-ui;background:#f4f6f8;color:#17202a;margin:0;padding:20px}}main{{max-width:850px;margin:auto}}.card{{background:white;padding:18px;border-radius:14px;margin:14px 0;box-shadow:0 2px 10px #0001}}button{{background:#1459c7;color:white;border:0;border-radius:8px;padding:10px 14px;font-weight:600}}.reject{{background:#555}}small,.muted{{color:#667085}}textarea,input,select{{width:100%;padding:10px;margin:6px 0 12px;box-sizing:border-box}}.pill{{background:#e9efff;padding:4px 8px;border-radius:20px}}</style>
    <main><h1>🎬 AISongMeda4 Autopilot</h1><p class="muted">Dashboard antrean video. Tidak ada unggahan otomatis.</p>{body}</main></html>''')

@app.get('/', response_class=HTMLResponse)
def home():
    con=db(); rows=con.execute('SELECT * FROM videos ORDER BY created_at DESC').fetchall(); con.close()
    cards=''
    for r in rows:
        actions=''
        if r['status']=='menunggu':
            actions=f'''<form method="post" action="/approve/{r['id']}" style="display:inline"><button>SETUJUI</button></form> <form method="post" action="/reject/{r['id']}" style="display:inline"><button class="reject">TOLAK</button></form>'''
        cards += f'''<section class="card"><b>{r['title']}</b> <span class="pill">{r['kind']}</span><p>Status: <b>{r['status']}</b></p><p>{r['script'][:500]}</p>{actions}</section>'''
    return page(f'''<section class="card"><h2>Masukkan ide video</h2><p class="muted">Versi awal ini menyiapkan antrean konsep. Generator video AI dan upload YouTube belum diaktifkan.</p>
    <form method="post" action="/create"><label>Judul/topik</label><input name="title" required><label>Format</label><select name="kind"><option>Shorts</option><option>Video panjang</option></select><label>Naskah/ide</label><textarea name="script" rows="5" required></textarea><button>MASUKKAN KE ANTREAN</button></form></section><h2>Antrean</h2>{cards or '<p>Belum ada video.</p>'}''')

@app.post('/create')
def create(title: str=Form(...), kind: str=Form(...), script: str=Form(...)):
    con=db(); con.execute('INSERT INTO videos VALUES (?,?,?,?,?,?,?)',(str(uuid.uuid4()),title,script,kind,'menunggu',datetime.now(timezone.utc).isoformat(),None)); con.commit(); con.close()
    return RedirectResponse('/',status_code=303)

@app.post('/approve/{video_id}')
def approve(video_id: str):
    # Records human approval only. No YouTube upload is configured in this starter.
    con=db(); con.execute("UPDATE videos SET status='disetujui — integrasi upload belum aktif' WHERE id=? AND status='menunggu'",(video_id,)); con.commit(); con.close()
    return RedirectResponse('/',status_code=303)

@app.post('/reject/{video_id}')
def reject(video_id: str):
    con=db(); con.execute("UPDATE videos SET status='ditolak' WHERE id=? AND status='menunggu'",(video_id,)); con.commit(); con.close()
    return RedirectResponse('/',status_code=303)

@app.get('/health')
def health(): return {'status':'ok','service':'AISongMeda4'}
