from pathlib import Path
from playwright.sync_api import sync_playwright
import json,zipfile,hashlib,copy,struct
with zipfile.ZipFile(next(Path('..').glob('2026-12-29*/design/*.figcraft'))) as z:
 d=json.loads(z.read('document.json'))
n=d['nodes']
base=n['3']
d.update(name='Feliz 2027',imageIndex=[],nodes={'1':n['1'],'2':n['2']},next_id=8)
n['1'].update(name='Ano Novo',children=[2])
n['2'].update(name='Feliz 2027',children=list(range(3,8)))
with zipfile.ZipFile('design/feliz-2027.figcraft','w',zipfile.ZIP_DEFLATED) as z, sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True)
 page=b.new_page(viewport={'width':1080,'height':1350})
 page.goto(Path('design/post.html').resolve().as_uri())
 page.evaluate('document.fonts.ready')
 for i,(name,sel) in enumerate([('Vidro e fundo','.luz,.vidro,.fundo'),('Marca','.topo'),('Título','h1'),('Assinatura','.sub'),('Fogos e confetes','')],3):
  if sel:
   page.evaluate("""s=>{document.body.style.background='transparent';for(let e of document.body.children)e.style.visibility=e.matches(s)?'visible':'hidden'}""",sel)
   data=page.screenshot(omit_background=True)
  else:
   page.goto(Path('animacao/capa.html').resolve().as_uri()+'?render')
   page.evaluate("()=>{ctx.translate(0,108);efeitos(ctx,179/30)}")
   data=page.screenshot(omit_background=True)
  pos=8;clean=data[:8]
  while pos<len(data):
   size=struct.unpack('>I',data[pos:pos+4])[0]+12
   if data[pos+4:pos+8] in (b'IHDR',b'IDAT',b'IEND'):clean+=data[pos:pos+size]
   pos+=size
  h=hashlib.sha256(clean).hexdigest()
  z.writestr('images/'+h,clean)
  d['imageIndex'].append(dict(hash=h,width=1080,height=1350))
  node=copy.deepcopy(base);node.update(id=i,name=name);node['fills'][0]['image']=h
  d['nodes'][str(i)]=node
 z.writestr('document.json',json.dumps(d,ensure_ascii=False))
 b.close()
