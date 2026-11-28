import io,re,zipfile,urllib.request
from pathlib import Path
from PIL import Image
root=Path('world-creator')
out=root/'assets'/'g9-preview'
out.mkdir(parents=True,exist_ok=True)
url='https://github.com/copperisbetter-lang/Wvlrp/releases/download/Gen9-a-fuckinggain/IM00086958-02_Genesis9StarterEssentials2Of3.zip'
archive=Path('/tmp/gen9-preview.zip')
urllib.request.urlretrieve(url,archive)
with zipfile.ZipFile(archive) as z:
 for n in range(1,5):
  matches=[p for p in z.namelist() if re.search(r'/Feminine_0'+str(n)+r'/',p,re.I) and re.search(r'_Head_D_1001\.jpg$',p,re.I)]
  assert len(matches)==1,(n,matches)
  im=Image.open(io.BytesIO(z.read(matches[0]))).convert('RGB')
  im.thumbnail((1024,1024),Image.Resampling.LANCZOS)
  im.save(out/f'option-{n}.jpg',quality=83,optimize=True)
src=(root/'young-explorer-character-preview-20261127.html').read_text()
src=src.replace('Native skin • Genesis 9 maps and run clip not in this export','Experimental G9 head-map previews; UV placement is NOT corrected')
src=src.replace('<nav><small>Experimental G9 head-map previews; UV placement is NOT corrected</small></nav>','<nav><button id="nativeSkin">Original skin</button>'+''.join(f'<button data-skin="{i}">G9 skin {i}</button>' for i in range(1,5))+'<small>Experimental G9 head-map previews; UV placement is NOT corrected</small></nav>')
src=src.replace('controls.maxPolarAngle=Math.PI/2','controls.maxPolarAngle=Math.PI-.06')
needle='scene.add(placement);mixer=new THREE.AnimationMixer(root);'
insert="""scene.add(placement);
const skinMeshes=[];root.traverse(o=>{if(o.isMesh&&o.material&&o.material.name.includes('real CC0 face and body skin UV')){o.material=o.material.clone();skinMeshes.push(o)}});
const originalMaps=skinMeshes.map(o=>o.material.map);
document.getElementById('nativeSkin').onclick=()=>{skinMeshes.forEach((o,i)=>{o.material.map=originalMaps[i];o.material.needsUpdate=true});status.textContent='Original skin'};
document.querySelectorAll('[data-skin]').forEach(b=>b.onclick=()=>{const n=b.dataset.skin;new THREE.TextureLoader().load('assets/g9-preview/option-'+n+'.jpg',tex=>{tex.colorSpace=THREE.SRGBColorSpace;tex.flipY=false;skinMeshes.forEach(o=>{o.material.map=tex;o.material.needsUpdate=true});status.textContent='G9 option '+n+' (unmapped preview — placement may be incorrect)'},undefined,e=>status.textContent='Skin load failed: '+e.message)});
mixer=new THREE.AnimationMixer(root);"""
assert needle in src
src=src.replace(needle,insert)
(root/'young-explorer-g9-skin-test-20261128.html').write_text(src)
print('Generated 4 resized authentic G9 maps and viewer')
