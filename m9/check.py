"""Offline browser regression checks against the original floating point .cube files."""
from verify import interp
import sys, zipfile
import numpy as np
from playwright.sync_api import sync_playwright
from build import load_looks, ROOT

if __name__=='__main__':
    z=zipfile.ZipFile(sys.argv[1])
    rng=np.random.default_rng(9)
    rgb=np.vstack([rng.integers(0,256,(2048,3)),np.arange(256)[:,None].repeat(3,axis=1)])
    errors=[]
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=sys.argv[2] if len(sys.argv)>2 else None)
        page=browser.new_page(viewport={'width':1240,'height':940})
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda req:errors.append(req.url) if req.url.startswith('http') else None)
        page.goto((ROOT/'M9-Darkroom.html').as_uri())
        page.wait_for_selector('[data-ready=yes]',timeout=8000)
        if '--shot' in sys.argv:page.screenshot(path='proof.png')
        for lang in ('en','ja','zh-Hans','zh-Hant'):
            page.select_option('#lang',lang)
            assert page.locator('#terms tr').count()==91
            assert page.evaluate("['F','SC','TC','JP'].every(f=>document.fonts.check('16px '+f))")
            page.click('#down');page.click('#set');page.click('#up');page.click('#menuBtn')
            assert page.evaluate("active===saved && mode==='menu'")
            page.click('#info')
            assert page.evaluate("mode==='info'")
        for idx,(name,cube) in enumerate(load_looks(z)):
            page.locator('#list button').nth(idx).click()
            assert page.inner_text('#title')==name
            measured=[]
            for grid,step in ((33,1),(17,2)):
                page.select_option('#grid',str(grid))
                out=np.array(page.evaluate("""rgb=>{
                let a=new ImageData(new Uint8ClampedArray(rgb.flatMap(c=>[...c,255])),rgb.length,1);
                return Array.from(render(a,data,active,+$('grid').value,1).data)
                }""",rgb.tolist())).reshape(-1,4)[:,:3]
                expected=interp(cube[::step,::step,::step],rgb)
                assert np.abs(out-expected).max()<=1.000001
                measured.append(out)
            diff=np.abs(measured[0]-measured[1])
            print(name, 'mean / max channel delta', round(diff.mean(),3),diff.max())
        page.set_input_files('#file',{'name':'test.png','mimeType':'image/png','buffer':z.read('test/texture/Synthetic_Input.png')})
        page.get_by_text('本機照片',exact=True).wait_for(timeout=8000)
        page.click('#compare')
        assert page.evaluate('original && ctx.getImageData(0,0,view.width,view.height).data.every((v,i)=>v===photo.data[i])')
        page.click('#demo')
        for w in (390,768,1280):
            page.set_viewport_size({'width':w,'height':880})
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        assert not errors,errors
        browser.close()
