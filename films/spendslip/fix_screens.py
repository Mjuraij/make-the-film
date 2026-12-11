# Remove the tap-indicator ring left on the "Download PDF" button in rep_month.
from PIL import Image; import numpy as np
p='assets/screens/rep_month.png'
a=np.asarray(Image.open(p).convert('RGB')).copy()
for y in range(654,720):
    for x in range(252,330):
        a[y,x]=a[y,230]
Image.fromarray(a).save(p)
# Wordmark -> alpha mask (purple ink on light background)
w=np.asarray(Image.open('assets/wordmark_src.png').convert('L')).astype(float)
bg=np.percentile(w,90); ink=np.percentile(w,1)
al=np.clip(((bg-w)/(bg-ink)-0.28)/0.62,0,1)
ys,xs=np.where(al>0.05); al=al[ys.min():ys.max()+1, xs.min():xs.max()+1]
Image.fromarray((al*255).astype(np.uint8),'L').save('assets/wordmark_alpha.png')
print(al.shape)
