"""Artificial observations only; not Bob Ross."""
import math

def fixture():
    obs=[(0,0)]*3+[(1,0)]*2+[(0,1)]*2+[(1,1)]*5
    p=7/12; u=1/math.sqrt(2); variants=[]
    for scaling in ("centered","standardized"):
        den=math.sqrt(p*(1-p)) if scaling=="standardized" else 1
        rows=[]
        for i,(a,b) in enumerate(obs):
            x,y=(a-p)/den,(b-p)/den
            rows.append(dict(episode_id=f"FIX-{i+1:02}",title=f"FICTICIO {i+1}",season=1,motifs=[k for k,z in zip(("A","B"),(a,b)) if z],scores={"PC1":(x+y)*u,"PC2":(x-y)*u},label_count=a+b,zero_record=a+b==0))
        eig=[sum(r["scores"][k]**2 for r in rows)/11 for k in ("PC1","PC2")]
        components=[dict(id=k,eigenvalue=e,variance_ratio=e/sum(eig),weights={"A":u,"B":u if i==0 else -u},interpretation_status="PENDING",parallel_q95=None,stability=None) for i,(k,e) in enumerate(zip(("PC1","PC2"),eig))]
        variants.append(dict(id=scaling,label=f"FICTICIO {scaling}",representation="labels",scaling=scaling,population="12 observaciones ficticias",period="Sin periodo real",transformation=scaling,redundancies="Fixture",sign_rule="Fixture",excluded_variables=["CONST_FICTICIA"],variables=[dict(id=k,definition="Artificial "+k,prevalence=p) for k in ("A","B")],total_variance=sum(eig),components=components,scores=rows,n=12))
    return dict(status="TEST_FIXTURE",method="PCA",source_commit="0"*40,dataset_hash="0"*64,approval_ref="TEST_ONLY",evidence_ref="tests/fixture.py",code_ref="tests/fixture.py",licence="Fixture sintético",reference_id="centered",variants=variants,comparisons=[dict(variant_id="standardized",common_n=12,method="Fixture",limitation="No evidencia",matches=[dict(reference_pc=k,variant_pc=k,orientation=1,score_correlation=1,identified=True) for k in ("PC1","PC2")],subspaces=[dict(reference_pcs=["PC1","PC2"],variant_pcs=["PC1","PC2"],angles_deg=[0,0],geometry="Espacio artificial común")])])
