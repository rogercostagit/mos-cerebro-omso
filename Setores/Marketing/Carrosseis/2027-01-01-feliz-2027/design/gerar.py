from pathlib import Path
import re
html=Path('../2026-12-23-feliz-natal/design/post.html').read_text(encoding='utf8')
html=html.replace('#C8102E','#3730A3').replace('255,120,130,.34','130,110,250,.23').replace('255,150,155','165,180,252').replace('Neste Natal, descanse.<br>Seu site fica','O ano vira.<br>Seu site continua').replace('Feliz Natal','Feliz Ano Novo').replace('98px','95px').replace('assets/rena.png','../imagens/ano-novo.png').replace('left:35px;top:20px;width:1010px','left:-100px;top:95px;width:1280px').replace('rena','vidro')
Path('design/post.html').write_text(html,encoding='utf8')
from playwright.sync_api import sync_playwright
from clean import clean
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome',headless=True)
 page=b.new_page(viewport={'width':1080,'height':1350})
 page.goto(Path('design/post.html').resolve().as_uri())
 page.evaluate('document.fonts.ready')
 print(page.locator('h1').bounding_box())
 page.screenshot(path='design/base.png')
 clean('design/base.png')
 b.close()

