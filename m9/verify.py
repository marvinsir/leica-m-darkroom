"""Run the actual packed JS renderer under Node 22+ and compare with NumPy."""
import json, subprocess, sys, zipfile
import numpy as np
from build import ROOT, load_looks
def interp(cube, rgb):
    side=len(cube)
    points=rgb[:,::-1]*(side-1)/255.
    base=np.minimum(points.astype(int),side-2)
    f=points-base
    out=np.zeros(rgb.shape,dtype=float)
    for delta in np.ndindex(2,2,2):
        weight=np.prod(np.where(delta,f,1-f),axis=1)
        out+=cube[tuple((base+delta).T)]*weight[:,None]
    return out*255

if __name__=='__main__':
    html=(ROOT/'M9-Darkroom.html').read_text()
    # Use the same decode path and interpolation code as the offline page.
    code=html.split('<script>')[1].split('</script>')[0]
    render=code[code.index('function render('):code.index('function screenDraw')]
    unpack=code[code.index(' const packed='):code.index(' names.forEach')]
    rgb=np.vstack([np.random.default_rng(9).integers(0,256,(2048,3)),np.arange(256)[:,None].repeat(3,axis=1)])
    js="""class ImageData {
      constructor(width,height){this.data=new Uint8ClampedArray(width*height*4)}
    }
    let data;
    """+render+unpack+'const rgb='+json.dumps(rgb.tolist())+""";
    const a={width:rgb.length,height:1,data:rgb.flatMap(c=>[...c,255])};
    console.log(JSON.stringify(Array.from({length:8},(_,i)=>
      [33,17].map(g=>Array.from(render(a,data,i,g,1).data)))));
    """
    run=subprocess.run(['node','--input-type=module'],input=js,text=True,capture_output=True,check=True)
    r=np.array(json.loads(run.stdout)).reshape(8,2,-1,4)[:,:,:,:3]
    for i,(name,cube) in enumerate(load_looks(zipfile.ZipFile(sys.argv[1]))):
        for ix in range(2):
            a=interp(cube[::ix+1,::ix+1,::ix+1],rgb)
            assert abs(r[i,ix]-a).max()<=1.00001
        d=abs(r[i,0]-r[i,1])
        print(name,'mean / max channel delta',round(d.mean(),3),d.max())
