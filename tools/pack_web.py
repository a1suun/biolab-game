"""Готовит браузерную версию для Cloudflare: там файл не может быть больше 25 МБ, поэтому движок сжимаем.
Запуск после экспорта: python3 tools/pack_web.py build/web"""
import gzip, os, sys
d = sys.argv[1]; w = f'{d}/index.wasm'
with open(w, 'rb') as f: data = f.read()
with open(f'{d}/engine.bin', 'wb') as f: f.write(gzip.compress(data, 9, mtime=0))
os.remove(w)
# на планшетах рисуем не больше 1,6 точки на пиксель, чтобы игра шла плавно
js = '''<script>addEventListener('pointerup',()=>setTimeout(()=>{const c=document.getElementById('canvas');if(window.wantMouse&&c&&!document.pointerLockElement&&c.requestPointerLock){try{const q=c.requestPointerLock();q&&q.catch&&q.catch(()=>{})}catch(e){}}},0),true)</script><script>if(navigator.maxTouchPoints>0){const d=Math.min(window.devicePixelRatio||1,1.6);Object.defineProperty(window,'devicePixelRatio',{get:()=>d})}</script><script>(()=>{const f=window.fetch.bind(window);window.fetch=async(u,o)=>{const s=String(u&&u.url||u);if(!s.split('?')[0].endsWith('index.wasm'))return f(u,o);
const r=await f('engine.bin',o);if(!r.ok)return r;return new Response(r.body.pipeThrough(new DecompressionStream('gzip')),{status:200,headers:{'content-type':'application/wasm'}})}})()</script>'''
p = f'{d}/index.html'; h = open(p, encoding='utf8').read(); assert '<head>' in h
open(p, 'w', encoding='utf8').write(h.replace('<head>', '<head>' + js, 1))
