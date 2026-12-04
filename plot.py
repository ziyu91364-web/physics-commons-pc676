"""Optional. Rebuild the figure for the PDF with NumPy and Matplotlib."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
t=np.linspace(0,1,501)
a=1+t+.01*np.exp(-.5)*(np.sin(t)-np.sin(1)*(1+t)/3)
bend=(a-a[0]*(1-t)-t*a[-1])*1e4
fig,ax=plt.subplots(1,2,figsize=(6.4,1.67),constrained_layout=True)
col='#006b66'
for p in ax:
    p.set_xticks([0,.5,1])
    p.set_xlabel('Time',fontsize=8,labelpad=0)
    p.tick_params(labelsize=8,length=2)
    p.spines[['top','right']].set_visible(False)
    p.spines[['left','bottom']].set_color('#879aa9')
    p.set_xlim(-.03,1.03)
ax[0].plot(t,a,color=col)
ax[0].plot([0,0],[0,a[0]],'--',color='#a05a2c')
ax[0].plot([1,1],[a[-1],3],'--',color='#a05a2c')
ax[0].set_yticks([0,1,2,3])
ax[0].set_title('Force with endpoint jumps',fontsize=9,color='#163552')
ax[1].fill_between(t,bend-3.28,bend+3.28,color='#c9e6e1')
ax[1].plot(t,bend,color=col)
ax[1].axhline(0,color='#879aa9',lw=.7)
ax[1].set_yticks([-3,0,3,6])
ax[1].set_title('Force minus its chord (× 10⁴)',fontsize=9,color='#163552')
fig.savefig(Path(__file__).parent/'tilt.pdf')
