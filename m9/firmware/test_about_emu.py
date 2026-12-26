"""Run inside the pinned LiJianle simulator with tools/ on PYTHONPATH."""
import base64
import io
import sys
import tempfile
import numpy as np
from PIL import Image
from uitest import Emu, Part

def capture(upd):
    with tempfile.TemporaryDirectory() as d:
        with Emu(upd,d) as e:
            part=Part(e,'about',d)
            e.on()
            part.ready()
            part.main_row(-6)
            frame=e.tap('set')
            out=io.BytesIO()
            Image.fromarray(frame).save(out,format='PNG')
            print('ABOUT_PNG='+base64.b64encode(out.getvalue()).decode(),flush=True)
            assert frame.shape==(240,320,3)
            logo=frame[49:93,18:62].astype(int)
            light=(logo.min(axis=2)>175)
            accent=(logo[:,:,0]>155)&(logo[:,:,1]<100)&(logo[:,:,2]<100)
            assert light.sum()>170 and accent.sum()>12, (light.sum(),accent.sum())
            assert light[:16,:16].any() and light[8:33,10:34].any() and accent[39:,28:].any()
            for y,end,x in [(42,72,74),(73,104,74),(112,149,12),(155,221,12)]:
                assert (frame[y:end,x:310].max(axis=2)>120).sum()>50, y
            e.switch('C')
            e.sleep(1500)
            assert np.array_equal(frame,e.settle())
            part.leave()
            assert not part.bad and e.state()['power']=='on',part.bad
        assert not e.crashed(),e.crashed()
    print('PASS About logo, accent, text regions, S/C and exit')
if __name__=='__main__':capture(sys.argv[1])
