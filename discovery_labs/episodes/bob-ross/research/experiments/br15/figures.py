"""Private, post-execution figures from actual authorized artifacts. No demo values."""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE="#326c78"
ORANGE="#b75a27"

def save(fig, folder, filename):
    fig.tight_layout()
    fig.savefig(folder/filename, dpi=160, bbox_inches="tight")
    plt.close(fig)

def render(folder,pred,coef,importance):
    # Caller has already gated real execution and restricted output outside Git.
    from audit import external
    external(folder)
    assoc=json.loads((folder/"ratings_associations.json").read_text())
    scores=json.loads((folder/"model_comparison.json").read_text())["scores"]
    n=len(pred)
    fig,ax=plt.subplots(figsize=(7,4))
    ax.hist(pred.votes,bins="auto",color=BLUE,edgecolor="white")
    ax.set(xlabel="Votos por episodio",ylabel="Episodios",title=f"Soporte de ratings válidos · n={n}")
    fig.text(.1,.01,"Votos no son observaciones independientes ni predictores.")
    save(fig,folder,"votes.svg")
    measured=[v for v in assoc["motifs"] if v["interval_95"] is not None]
    if measured:
        measured=sorted(measured,key=lambda r:r["adjusted"])
        fig,ax=plt.subplots(figsize=(8,max(4,len(measured)*.36)))
        for i,v in enumerate(measured):
            lo,hi=v["interval_95"]
            ax.plot([lo,hi],[i,i],color=BLUE)
            ax.scatter(v["adjusted"],i,color=ORANGE)
        ax.set_yticks(range(len(measured)),[f"{v['feature']} ({v['present_n']}/{v['absent_n']})" for v in measured])
        ax.axvline(0,color="gray",ls="--")
        ax.set(xlabel="Diferencia presencia−ausencia (puntos; IC bootstrap por temporada)",title=f"Preferencias ajustadas · n={n}")
        save(fig,folder,"motifs.svg")
    fig,axs=plt.subplots(1,2,figsize=(9,4.5))
    axs[0].scatter(pred.rating,pred.M12,color=BLUE,alpha=.55)
    axs[0].plot([1,10],[1,10],color="gray",ls="--")
    axs[0].set(xlabel="Rating real",ylabel="Predicción OOF Elastic Net",xlim=(1,10),ylim=(1,10))
    axs[1].hist(pred.rating-pred.M12,bins="auto",color=BLUE)
    axs[1].axvline(0,color="gray",ls="--")
    axs[1].set(xlabel="Residual (real−predicho)",ylabel="Episodios")
    fig.suptitle(f"Temporadas no vistas · n={n}")
    save(fig,folder,"oof.svg")
    names=list(scores)
    fig,axs=plt.subplots(1,2,figsize=(10,4))
    axs[0].barh(names,[scores[k]["mae"] for k in names],color=BLUE)
    axs[0].set(xlabel="MAE OOF (puntos; menor mejor)")
    for i,k in enumerate(names):
        d=scores[k]["delta_vs_b0"]
        axs[1].plot(d["ci95"],[i,i],color=BLUE)
        axs[1].scatter(d["delta_mae"],i,color=ORANGE)
    axs[1].set_yticks(range(len(names)),names)
    axs[1].axvline(0,color="gray",ls="--")
    axs[1].set(xlabel="Mejora MAE vs B0 (positiva mejor; IC 95%)")
    fig.suptitle(f"Comparación pareada · n={n}")
    save(fig,folder,"models.svg")
    for name,table,col,title in [
        ("elastic",coef,"median","Coeficiente estandarizado mediano de Elastic Net"),
        ("forest",importance,"weighted_delta_mae","Importancia RF: aumento MAE al permutar en test")]:
        tab=table.sort_values(col)
        fig,ax=plt.subplots(figsize=(8,max(5,len(tab)*.3)))
        ax.barh(tab.feature,tab[col],color=BLUE)
        ax.axvline(0,color="gray")
        ax.set(xlabel="Puntos de rating / cambio de MAE",title=title)
        save(fig,folder,name+".svg")

def coverage_plot(folder,report):
    from audit import external
    external(folder)
    seasons=report["host_season"]
    xs=sorted(map(int,seasons))
    fig,ax=plt.subplots(figsize=(10,4))
    ax.bar(xs,[seasons[str(s)]["n_candidates"] for s in xs],color="#c5c4bd",label="Candidatos del catálogo")
    ax.bar(xs,[seasons[str(s)]["valid"] for s in xs],color=BLUE,label="Rating y enlace válidos")
    ax.set(xlabel="Temporada ordinal",ylabel="Episodios",title="Cobertura anfitrión: enlace y rating válidos vs candidatos")
    ax.legend()
    save(fig,folder,"coverage.svg")
