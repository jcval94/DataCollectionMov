"""Compact reproducible figures from frozen summaries; no third-party images."""
import json, sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
base=Path(sys.argv[1]); out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
s=json.loads((base/'summary.json').read_text())['aggregate']
p=json.loads((base/'pca_oos.json').read_text())['aggregate']
plt.rcParams.update({'font.size':12,'axes.spines.top':False,'axes.spines.right':False,'svg.hashsalt':'T26','font.family':'DejaVu Sans'})
blue='#2878A0'; orange='#BD6A2F'; grey='#9BA4AD'
fig,axs=plt.subplots(1,3,figsize=(13,4.8),layout='constrained')
for ax,sec,keys,labels,metric,title in [
 (axs[0],'episode',['historical','last13','logistic'],['Histórico','Últimos 13','Logística'],'brier','Episodio · Brier'),
 (axs[1],'season',['historical','previous','six'],['Histórico','Anterior','Últimas 6'],'mae','Temporada · MAE'),
 (axs[2],'rollout',['episode','season','selected_combo'],['Episodio','Temporada','Combinado'],'mae','Simular 13 · MAE')]:
    vals=[s[sec][k][metric] for k in keys]; bars=ax.bar(labels,vals,color=[grey,blue,orange]); ax.set_title(title,fontweight='bold')
    ax.set_ylim(0,max(vals)*1.25);ax.bar_label(bars,fmt='%.3f',padding=3);ax.tick_params(axis='x',labelrotation=17);ax.grid(axis='y',alpha=.16)
fig.suptitle('Predecir Bob Ross: 20 temporadas simuladas retrospectivamente · menor error es mejor',fontsize=14)
fig.savefig(out/'comparacion.svg',metadata={'Date':None});plt.close(fig)
fig,axs=plt.subplots(1,2,figsize=(10,4.8),layout='constrained')
labels=[('Estand.' if r['standardized'] else 'Centrado')+' · '+str(r['rank']) for r in p];x=np.arange(len(p));w=.35
axs[0].bar(x-w/2,[r['random_error'] for r in p],w,label='Subespacio aleatorio',color=grey);bars=axs[0].bar(x+w/2,[r['error'] for r in p],w,label='PCA',color=blue);axs[0].bar_label(bars,fmt='%.2f',padding=3);axs[0].set_title('Error de reconstrucción normalizado');axs[0].set_ylim(0,1.05);axs[0].legend(fontsize=9)
bars=axs[1].bar(x,[r['neighbor_jaccard'] for r in p],color=blue);axs[1].bar_label(bars,fmt='%.2f',padding=3);axs[1].axhline(.30,color=orange,ls='--',label='Umbral exploratorio');axs[1].set_title('Concordancia de 10 vecinos · Jaccard');axs[1].set_ylim(0,1);axs[1].legend(fontsize=9)
for ax in axs:ax.set_xticks(x,labels,rotation=22);ax.grid(axis='y',alpha=.16)
fig.suptitle('PCA fuera de muestra · 20 temporadas · 12 familias de motivos',fontsize=14)
fig.savefig(out/'pca_utilidad.svg',metadata={'Date':None});plt.close(fig)
