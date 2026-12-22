"""Original charts and a curated set, independent of model selection."""
import csv
import json
from pathlib import Path
import argparse
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from temporal import read_inputs, write_csv

plt.rcParams.update({'svg.hashsalt':'ross-t25','font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'font.size':10,'axes.titleweight':'bold'})
COLORS=['#276f73','#d1a34b','#9b5975']

def save(fig,path):
    fig.tight_layout();fig.savefig(path,format='svg',metadata={'Date':None});plt.close(fig)
def readcsv(p):
    with p.open(newline='') as f:return list(csv.DictReader(f))
def main(root,out,figures):
    figures.mkdir(parents=True,exist_ok=True)
    t=json.loads((out/'temporal/summary.json').read_text())['results']['all']
    fig,ax=plt.subplots(figsize=(9,4))
    labels=['Beta-binomial','Copiar anterior','Promedio histórico']
    for i,key in enumerate(t['backtest_mae']):
        values=[t['backtest_mae'][key],t['holdout_mae'][key]]
        bars=ax.bar(np.arange(2)+(i-1)*.24,values,.22,label=labels[i],color=COLORS[i])
        ax.bar_label(bars,fmt='%.3f',padding=3,fontsize=9)
    ax.set_xticks([0,1],['20 temporadas de prueba\n(S11–S30)','Temporada reservada\n(S31)']);ax.set_ylim(0,1.05)
    ax.set_ylabel('Error por motivo\n(en 13 episodios; menor es mejor)')
    ax.set_title('¿Se puede anticipar una temporada?');ax.legend(frameon=False,loc='upper center',ncol=3)
    save(fig,figures/'temporal_mae.svg')
    pred={r['motif']:r for r in readcsv(out/'temporal/predict.csv') if r['population']=='all' and r['season']=='31'}
    obs={r['motif']:float(r['nominal_count']) for r in readcsv(out/'temporal/observed31.csv') if r['population']=='all'}
    names=list(pred);y=np.arange(len(names))
    fig,ax=plt.subplots(figsize=(9,10))
    ax.scatter([obs[n] for n in names],y,color='#1b252b',label='Real S31',s=20,zorder=5)
    for i,key in enumerate(('beta_binomial','previous','historical')):
        ax.scatter([float(pred[n][key]) for n in names],y+(.12*(i-1)),color=COLORS[i],marker=['o','s','^'][i],s=22,label=labels[i],alpha=.8)
    ax.set_yticks(y,names);ax.invert_yaxis();ax.set_xticks(range(14));ax.set_xlabel('Fichas con el motivo, de 13');ax.grid(axis='x',alpha=.2)
    ax.set_title('Lo esperado frente a lo anotado (29 motivos)');ax.legend(frameon=False,loc='lower right')
    save(fig,figures/'temporal_s31.svg')
    # Proposed curatorial cards: deterministic earliest distinct host-coded episode
    # satisfying one explicitly chosen motif; no fit, sampling or claim of unseen paintings.
    rows,defs=read_inputs(root);targets=[('Aurora','AURORA_BOREALIS'),('Faro','LIGHTHOUSE'),('Barco','BOAT'),('Fogata','FIRE'),('Sendero','PATH'),('Nieve y montaña','SNOWY_MOUNTAIN'),('Desierto','CACTUS'),('Mar','OCEAN'),('Cascada','WATERFALL'),('Niebla','FOG'),('Luna','MOON'),('Puente','BRIDGE'),('Flores','FLOWERS')]
    used=set();cards=[]
    for n,(caption,tag) in enumerate(targets,1):
        r=next(r for r in sorted(rows,key=lambda r:r['EPISODE']) if r[tag]=='1' and r['GUEST']=='0' and r['EPISODE'] not in used|{'S29E06'})
        used.add(r['EPISODE']);marks=[name for name,cols in defs.items() if any(int(r[c]) for c in cols)]
        cards.append([n,caption,tag,r['EPISODE'],r['TITLE'].strip('"'),' / '.join(marks)])
    write_csv(figures/'curatorial_cards.csv',['card','idea','source_tag','example_episode','title','catalogue_motifs'],cards)
    if not (out/'pca/summary.json').exists():return
    p=json.loads((out/'pca/summary.json').read_text())['variants']
    names=['familias_centrado_381','familias_estandarizado_381','etiquetas_centrado_381','etiquetas_estandarizado_381','reduced_with_frame_centrado_381','reduced_with_frame_estandarizado_381','reduced_without_frame_centrado_381','reduced_without_frame_estandarizado_381']
    fig,ax=plt.subplots(figsize=(9,5.7))
    mat=np.array([[a['cosine_p10'] for a in p[k]['axes']] for k in names])
    im=ax.imshow(mat,vmin=.4,vmax=1,cmap='YlGnBu',aspect='auto')
    for i,k in enumerate(names):
        for j,a in enumerate(p[k]['axes']):
            ax.text(j,i,f"{mat[i,j]:.2f}"+(' *' if a['passes_geometry'] else ''),ha='center',va='center',color='white' if mat[i,j]>.83 else '#152328')
    ax.set_yticks(range(len(names)),['12 familias · centrado','12 familias · escala igual','60 etiquetas · centrado','60 etiquetas · escala igual','Reducción con marco · centrado','Reducción con marco · escala igual','Reducción sin marco · centrado','Reducción sin marco · escala igual'])
    ax.set_xticks(range(4),['PC1','PC2','PC3','PC4']);ax.set_title('¿Cuánto se repite la misma dirección?')
    fig.colorbar(im,ax=ax,label='Coseno P10, 399 remuestreos');fig.text(.12,.01,'* Supera controles internos y de concordancia implementados; revisión pendiente.',fontsize=9)
    save(fig,figures/'pca_stability.svg')
    # Show the actual score geometry for the original 12-family standardized specification,
    # explicitly marked provisional, even if the original axes fail stability.
    scores=readcsv(out/'pca/familias_estandarizado_381/scores.csv')
    axd=p['familias_estandarizado_381']['axes']
    fig,ax=plt.subplots(figsize=(8,5))
    ax.scatter([float(r['PC1']) for r in scores],[float(r['PC2']) for r in scores],s=13,alpha=.55,color='#276f73')
    ax.axhline(0,color='#a3a3a3',lw=.7);ax.axvline(0,color='#a3a3a3',lw=.7)
    ax.set_xlabel(f"PC1 ({axd[0]['variance']*100:.1f}% de variación)");ax.set_ylabel(f"PC2 ({axd[1]['variance']*100:.1f}% de variación)")
    ax.set_title('381 fichas proyectadas · 12 familias estandarizadas\nAnálisis provisional, no parecido visual')
    save(fig,figures/'pca_projection.svg')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path);p.add_argument('figures',type=Path);a=p.parse_args();main(a.root,a.out,a.figures)
