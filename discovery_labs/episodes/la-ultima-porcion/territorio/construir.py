"""Genera un corte de AGEB y audita su enlace con el Censo 2020."""
import hashlib, json, sys, zipfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import urlopen
import geopandas as gpd
import pandas as pd

raw = Path(sys.argv[1] if len(sys.argv)>1 else 'raw')
raw.mkdir(exist_ok=True)
out = Path('resultados')
out.mkdir(exist_ok=True)
manifest, rows, layers, missing = [], [], [], []
cities = {'09':('CDMX',None),'07':('Tapachula','089'),'12':('Acapulco','001'),
          '21':('Puebla','114'),'02':('Tijuana','004')}

def source(name,url):
    path = raw/name
    if not path.exists():
        with urlopen(url, timeout=180) as response:
            if response.geturl()!=url:
                raise ValueError('Revisar redirección '+response.geturl())
            data = response.read()
        if data.lstrip().startswith(b'<'):
            raise ValueError('HTML inesperado '+url)
        path.write_bytes(data)
    manifest.append(dict(file=name,url=url,bytes=path.stat().st_size,
        saved_utc=datetime.fromtimestamp(path.stat().st_mtime,timezone.utc).isoformat(),
        sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    return path

for e,(city,mun) in cities.items():
    z = source(f'c{e}.zip',f'https://www.inegi.org.mx/contenidos/programas/ccpv/2020/datosabiertos/ageb_manzana/ageb_mza_urbana_{e}_cpv2020_csv.zip')
    with zipfile.ZipFile(z) as archive:
        assert archive.testzip() is None
        member, = [x for x in archive.namelist() if '/conjunto_de_datos/' in x and x.endswith('.csv')]
        with archive.open(member) as f:
            d = pd.read_csv(f,dtype=str,usecols=['ENTIDAD','MUN','LOC','AGEB','MZA','POBTOT'])
    assert d.ENTIDAD.eq(e).all()
    d = d[d.MUN.ne('000') & (d.MUN.eq(mun) if mun else True)].copy()
    total = d.loc[d.LOC.eq('0000') & d.AGEB.eq('0000') & d.MZA.eq('000'),'POBTOT']
    assert len(total)==(1 if mun else 16)
    a = d[d.LOC.ne('0000') & d.AGEB.ne('0000') & d.MZA.eq('000')].copy()
    a['cvegeo'] = a.ENTIDAD+a.MUN+a.LOC+a.AGEB
    a['pob20'] = a.POBTOT.astype(int)
    a['ciudad'] = city
    assert a.cvegeo.str.len().eq(13).all() and a.cvegeo.is_unique
    obj = json.loads(source(f'g{e}.json',f'https://gaia.inegi.org.mx/wscatgeo/v2/geo/agebu/{e}').read_bytes())
    assert 'diciembre de 2025' in obj['metadatos']['Fuente_informacion_vectorial']
    assert len(obj['features'])==int(obj['totalReg'])
    features = [f for f in obj['features'] if not mun or f['properties']['cve_mun']==mun]
    assert all(f['geometry']['crs']['properties']['name']=='EPSG:6365' for f in features)
    g = gpd.GeoDataFrame.from_features(features,crs=6365)[['cvegeo','geometry']]
    assert g.cvegeo.str.startswith(e+(mun or '')).all() and g.cvegeo.str.len().eq(13).all()
    assert g.cvegeo.is_unique and not g.geometry.is_empty.any() and not g.geometry.isna().any()
    bad = ~g.is_valid
    g['reparada'] = bad.astype(int)
    g.loc[bad,'geometry'] = g.loc[bad,'geometry'].make_valid()
    assert g.is_valid.all() and g.geom_type.isin(['Polygon','MultiPolygon']).all()
    layer = g.merge(a[['cvegeo','pob20']],how='left',validate='one_to_one',on='cvegeo')
    layer['ciudad'] = city
    layer['pob20'] = layer.pob20.astype('Int64')
    layers.append(layer)
    lost = a[~a.cvegeo.isin(g.cvegeo)]
    missing.append(lost[['ciudad','cvegeo','pob20']])
    assert layer.pob20.sum()+lost.pob20.sum()==a.pob20.sum()<=total.astype(int).sum()
    rows.append([city,total.astype(int).sum(),a.pob20.sum(),len(a),len(g),layer.pob20.count(),
                 len(lost),lost.pob20.sum(),layer.pob20.isna().sum(),bad.sum()])
summary = pd.DataFrame(rows,columns='ciudad total_municipal pob_ageb20 ageb20 poligonos25 comunes solo20 pob_solo20 solo25 reparadas'.split())
print(summary.to_string(index=False))
summary.to_csv(out/'cobertura.csv',index=False)
pd.concat(missing).to_csv(out/'sin_poligono.csv',index=False)
geo = pd.concat(layers,ignore_index=True)
geo.to_file(out/'ageb.shp',encoding='UTF-8',index=False)
check = gpd.read_file(out/'ageb.shp')
assert check.cvegeo.tolist()==geo.cvegeo.tolist() and check.is_valid.all()
assert check.pob20.fillna(-1).tolist()==geo.pob20.fillna(-1).tolist()
(out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
fig, axes = plt.subplots(2,3,figsize=(15,9))
for ax, (city, group) in zip(axes.flat,geo.groupby('ciudad',sort=False)):
    group = group.to_crs(6372)
    group.plot(ax=ax,color=group.pob20.isna().map({True:'#dd5629',False:'#126860'}),linewidth=0)
    n = group.pob20.count()
    ax.set_title(f'{city}   {n:,} de {len(group):,}',loc='left',fontsize=14)
    ax.set_axis_off()
axes[1,2].axis('off')
axes[1,2].legend(handles=[Patch(color='#126860',label='Clave compartida'),Patch(color='#dd5629',label='Sin clave en el censo urbano')],loc='upper left',frameon=False,fontsize=12)
axes[1,2].text(0.02,0.55,'23 claves censales sin polígono\nquedan fuera del mapa. Suman\n35,115 habitantes en 2020.\n\nCada panel usa su propia escala.',transform=axes[1,2].transAxes,fontsize=12,va='top')
fig.suptitle('¿Cuántas AGEB urbanas de 2025 conservan una clave del Censo 2020?',fontsize=19,y=.98)
fig.text(.04,.025,'INEGI  ·  Marco Geoestadístico, diciembre de 2025 y Censo 2020  |  Coincidencia de clave. Los límites pueden haber cambiado.',fontsize=11)
fig.tight_layout(rect=[.02,.05,.98,.95])
fig.savefig(out/'cobertura.png',dpi=155)
