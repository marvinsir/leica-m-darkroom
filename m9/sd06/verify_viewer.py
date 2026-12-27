"""Compare the offline browser preview to the independent numerical camera model."""
import json,sys,base64,zipfile
from pathlib import Path
import numpy as np
from playwright.sync_api import sync_playwright
here=Path(__file__).resolve().parents[1]/'preview04'
sys.path.insert(0,str(here.parent/'firmware'))
sys.path.insert(0,str(here.parent/'firmware/sd'))
from fit_camera_residual import correction,unpack
import m9l
source=Path(sys.argv[1])
catalog=json.loads((here/'looks.json').read_text())
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=sys.argv[2])
    page=browser.new_page(viewport={'width':390,'height':844})
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:errors.append(r.url) if not r.url.startswith('file:') else None)
    page.goto(source.resolve().as_uri())
    for i in range(3):
        page.select_option('#lang',index=i)
        assert page.evaluate('document.body.scrollWidth<=innerWidth')
    rgb=np.random.default_rng(852).integers(0,256,(4096,3))
    rgba=base64.b64encode(np.column_stack((rgb,np.full(4096,255))).astype('uint8').tobytes()).decode()
    bank=here.parent/'firmware/sd/bank'
    for name,item in catalog.items():
        f=bank/item['file']
        page.set_input_files('#card',f)
        page.wait_for_function("n=>document.querySelector('#right').textContent===n",arg=name)
        with page.expect_download() as info:
            page.locator('#save').click()
        download=info.value
        assert download.suggested_filename=='M9LOOK.M9L' and download.path().read_bytes()==f.read_bytes()
        js=page.evaluate("b=>btoa(String.fromCharCode(...apply(Uint8ClampedArray.from(atob(b),x=>x.charCodeAt(0)),decode(active))))",rgba)
        actual=np.frombuffer(base64.b64decode(js),'u1').reshape(-1,4)[:,:3]
        expected=correction(rgb,unpack(m9l.read_file(f)[1]))
        assert np.array_equal(actual,expected),name
    page.set_input_files('#card',bank/'SILVER.M9L')
    page.wait_for_function("()=>document.querySelector('#msg').textContent.length>0")
    page.set_input_files('#pic',here.parent/'test05/About.png')
    page.wait_for_function("()=>document.querySelector('canvas').width===320")
    page.locator('nav button').first.click()
    page.locator('#split').press('Home')
    page.locator('#sample').click()
    assert not errors,errors
    browser.close()
print('PASS • 28672 RGB comparisons, seven SD profiles, excluded file, local PNG, three languages, 390px layout, no external requests')
