"""Offline browser check; embeds the same local site files to avoid browser navigation restrictions. Requires playwright and Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os, shutil, base64, mimetypes, re, json
ROOT=Path(__file__).resolve().parents[1]
(ROOT/'previews').mkdir(exist_ok=True)
def data(p):
 p=ROOT/p;return 'data:'+ (mimetypes.guess_type(str(p))[0] or 'application/octet-stream')+';base64,'+base64.b64encode(p.read_bytes()).decode()
html=(ROOT/'index.html').read_text();css=(ROOT/'css/style.css').read_text();js=(ROOT/'js/main.js').read_text();config=(ROOT/'js/config.js').read_text()
css=re.sub(r"url\(['\"]?\.\./(assets/[^)'\"]+)['\"]?\)",lambda m:'url("'+data(m[1])+'")',css)
html=re.sub(r'((?:src|srcset|href)=["\'])(assets/[^"\']+)(["\'])',lambda m:m[1]+data(m[2])+m[3],html)
html=html.replace('<link rel="stylesheet" href="css/style.css">','<style>'+css+'</style>').replace('<script defer src="js/config.js"></script>','').replace('<script defer src="js/main.js"></script>','')
assets={f.name:data(f.relative_to(ROOT)) for f in (ROOT/'assets/04_gallery').iterdir() if f.is_file()}
js=js.replace('path+g[0]','window.__qaAssets[g[0]]')
def content(conf=config, mock=False):
 extra="Object.defineProperty(navigator,'clipboard',{value:{writeText:async v=>{window.__copied=v;}}});Object.defineProperty(window,'isSecureContext',{value:true});" if mock else ''
 return html.replace('</body>','<script>'+extra+'window.__qaAssets='+json.dumps(assets)+';'+conf+'\n'+js+'</script></body>')
errors=[];results=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'),headless=True,args=['--no-sandbox'])
 for w,h in [(1440,900),(1024,768),(768,1024),(390,844),(320,720)]:
  ctx=b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce');page=ctx.new_page();page.on('pageerror',lambda e: errors.append(str(e)));page.set_content(content(),wait_until='load');assert page.locator('#contract').inner_text()=='Coming Soon';assert page.locator('#copy-ca').is_disabled();assert page.locator('#thumbs button').count()==6
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),f'overflow {w}'
  if w<=850:
   page.locator('.menu-toggle').click();assert page.locator('#nav').is_visible();page.locator('#nav a[href="#gallery"]').click();assert not page.locator('#nav').is_visible()
  page.locator('#next').click();assert page.locator('#frame-index').inner_text()=='02 / 06';page.locator('#prev').click();assert page.locator('#frame-index').inner_text()=='01 / 06';page.locator('#thumbs button').nth(4).click();assert page.locator('#gallery-title').inner_text()=='Inside the strategy';page.locator('#open-art').click();assert page.locator('dialog').is_visible();page.keyboard.press('Escape');assert not page.locator('dialog').is_visible();page.locator('#autoplay').click();assert page.locator('#autoplay').get_attribute('aria-pressed')=='true';page.locator('#autoplay').click();assert page.locator('#autoplay').get_attribute('aria-pressed')=='false';page.locator('#thumbs button').first.click()
  page.locator('#community').scroll_into_view_if_needed();assert abs(page.locator('.header').bounding_box()['y'])<1
  page.evaluate('window.scrollTo(0,0)');page.wait_for_timeout(150)
  assert page.evaluate("[...document.images].filter(i=>i.complete&&i.naturalWidth===0&&i.getAttribute('src')).length===0")
  if w==1440: page.screenshot(path=str(ROOT/'previews/desktop.jpg'),full_page=True,type='jpeg',quality=84)
  if w==390: page.screenshot(path=str(ROOT/'previews/mobile.jpg'),full_page=True,type='jpeg',quality=84)
  results.append(f'PASS {w}x{h}: layout, menu, gallery, modal, pre-launch CA, sticky header');ctx.close()
 page=b.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(content("window.GROKLIVE_CONFIG={contractAddress:'0x1234567890123456789012345678901234567890',network:'Ethereum',totalSupply:'1B',tax:'0%',links:{x:'https://example.com',buy:'https://example.com'}};",True),wait_until='load');assert page.locator('#copy-ca').is_enabled();page.locator('#copy-ca').click();page.wait_for_function("document.querySelector('#copy-feedback').textContent.includes('copied')");assert page.evaluate('window.__copied')=='0x1234567890123456789012345678901234567890';assert page.locator('[data-link=buy]').is_visible();results.append('PASS simulated valid CA: display, mocked clipboard, configured links');b.close()
assert not errors,errors
print('\n'.join(results));print('PASS zero JS runtime errors in offline rendering')
