"""Build a self-contained, BLOCKED-state report from verified Ross counts only."""
from pathlib import Path
from audit import ross_frame, HERE

def render():
    df=ross_frame()
    n=len(df); host=int(df.guest.eq(0).sum()); guest=n-host
    assert (n,host,guest)==(403,381,22)
    left=host/n*100
    right=guest/n*100
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>BR-15 · El cuadro y el público</title>
<style>
:root{{--ink:#233333;--muted:#4b6061;--paper:#f6f2e8;--card:#fffefa;--teal:#326c78;--orange:#a34925;--line:#d8d7ce}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font-family:system-ui,sans-serif;line-height:1.6}}
main{{max-width:1060px;margin:auto;padding:2rem 1.25rem 4rem}}h1{{font:700 clamp(2.3rem,6vw,4.3rem)/1.05 Georgia,serif;margin:.5rem 0 1rem}}h2{{font:700 1.8rem/1.2 Georgia,serif}}h3{{margin:.4rem 0}}small,.sub{{color:var(--muted)}}.kicker{{text-transform:uppercase;letter-spacing:.16em;font-size:.75rem;font-weight:bold;color:var(--teal)}}.alert{{border-left:5px solid var(--orange);padding:1rem;background:#fff4e7;margin:1.35rem 0}}.panel{{background:var(--card);border:1px solid var(--line);border-radius:15px;padding:clamp(1rem,3vw,2rem);margin:1.1rem 0}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,235px),1fr));gap:1rem}}.grid>div{{border:1px solid var(--line);border-radius:12px;padding:1rem}}.stat{{font:700 2.05rem Georgia;color:var(--teal);display:block}}.bar{{height:24px;display:flex;overflow:hidden;border-radius:8px;background:#ddd}}.host{{width:{left:.8f}%;background:var(--teal)}}.guest{{width:{right:.8f}%;background:#e4ae72}}.legend{{display:flex;gap:1.2rem;flex-wrap:wrap;margin:.6rem 0}}.dot{{display:inline-block;width:.85rem;height:.85rem;border-radius:3px;margin-right:.35rem}}.flow{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,170px),1fr));gap:.8rem;list-style:none;padding:0}}.flow li{{border-top:4px solid var(--teal);padding:.65rem;background:#eef4f3;border-radius:6px}}.flow li.lock{{border-color:var(--orange);background:#fff0e4}}.tag{{font-weight:700;font-size:.78rem;color:var(--orange)}}table{{border-collapse:collapse;width:100%;font-size:.91rem}}th,td{{text-align:left;vertical-align:top;padding:.6rem;border-bottom:1px solid var(--line)}}th{{background:#eef4f3}}.tablewrap{{overflow:auto}}code{{overflow-wrap:anywhere}}a{{color:#205d6d}}a:focus-visible{{outline:3px solid var(--orange)}}footer{{font-size:.85rem;color:var(--muted)}}.figure{{margin:1rem 0}}.figcaption{{font-size:.9rem;color:var(--muted)}}@media(max-width:430px){{main{{padding:1.1rem .7rem 2rem}}h2{{font-size:1.5rem}}table{{font-size:.83rem}}}}
</style></head><body><main>
<p class="kicker">AI Discovery Labs · Bob Ross · BR-15 · 29 nov 2026</p>
<h1>El cuadro y el público</h1>
<p>Antes de ser una voz familiar en televisión, Bob Ross sirvió veinte años en la Fuerza Aérea; en Alaska conoció paisajes que inspirarían su repertorio. El programa enseñó óleo húmedo sobre húmedo entre 1983 y 1994 e incluyó invitados como Steve Ross. Algunos cuadros tienen versiones de estudio, grabación y libro. Ross murió de linfoma en 1995. No hay fechas de creación ni estados emocionales medidos en este catálogo; la colección museística y los derechos de reproducción tampoco son equivalentes. <a href="../../CONTEXT_BRIEF.md">Contexto documentado</a>.</p>
<h2>Resumen ejecutivo</h2>
<p>¿Prefirieron los espectadores los lagos, la nieve o las cabañas? ¿Podemos pronosticar la valoración de un episodio que nunca vimos solo a partir de sus motivos? IMDb ofrece el esquema necesario, pero no tenemos derechos compatibles ni un snapshot autorizado para comprobar la cobertura. <strong>No hemos entrenado ni medido la relación.</strong> Dejamos diseño, código, controles de enlace y pruebas con ejemplos artificiales para que el análisis real pueda comenzar sin fugas.</p>
<div class="alert" role="status"><strong>Bloqueado: derechos, enlace y aprobación científica.</strong><br>Ratings, votos y cobertura: no medidos. No significan cero. No se ha descargado ni copiado ningún registro de ratings de IMDb.</div>
<section class="panel">
<h2>01 · Lo que sí sabemos del catálogo</h2>
<div class="grid"><div><span class="stat">{n}</span>episodios candidatos</div><div><span class="stat">{host}</span>etiquetados GUEST=0</div><div><span class="stat">{guest}</span>etiquetados GUEST=1</div></div>
<figure class="figure"><div class="bar" role="img" aria-label="{host} de {n} episodios anfitrión; {guest} de {n} invitados"><div class="host"></div><div class="guest"></div></div>
<div class="legend"><span><i class="dot" style="background:var(--teal)"></i>Anfitrión: {host}/{n}</span><span><i class="dot" style="background:#e4ae72"></i>Invitados: {guest}/{n}</span></div>
<figcaption class="figcaption">Población candidata según CSV fijo, 31 temporadas × 13. La barra no representa cobertura de IMDb. La sensibilidad excluye tres registros con cero etiquetas, no tres cuadros vacíos comprobados (378 candidatos).</figcaption></figure>
</section>
<section class="panel">
<h2>02 · La unión no es por título</h2>
<ol class="flow"><li><b>Catálogo Ross</b><br>SxxExx · título de control · motivos</li><li class="lock"><b>Ficheros oficiales</b><br>Serie → tconst → rating y votos</li><li class="lock"><b>Cotejo y cuarentena</b><br>Unicidad · discrepancias · muestra manual</li><li class="lock"><b>Puerta estadística</b><br>≥200 anfitriones y ≥20 temporadas válidas</li></ol>
<p>La identidad candidata es <a href="https://www.imdb.com/title/tt0383795/">The Joy of Painting</a>. <a href="https://data.imdb.com/non-commercial-datasets/">Documentación IMDb</a> describe los campos; no confirma cuántas filas corresponden a nuestros episodios. <a href="https://www.imdb.com/conditions">Condiciones de uso</a> y <a href="https://help.imdb.com/article/imdb/general-information/can-i-use-imdb-data-in-my-software/G5JTRESSHJBBHTGX">licencia no comercial</a> restringen extracción y reutilización. La evaluación educativa no puede asumir autorización.</p>
</section>
<section class="panel">
<h2>03 · De preferencia a predicción</h2>
<p>Primero compararemos ratings con y sin cada motivo dentro de temporada. Los efectos se expresarán en puntos IMDb y se acompañarán de n, intervalo por temporadas y corrección por comparaciones múltiples. Cabaña×invierno y lago×río son contrastes secundarios fijados antes de ver ratings. Una relación estadística no implica causa ni utilidad predictiva.</p>
<div class="tablewrap"><table><thead><tr><th>Método</th><th>Información de entrada</th><th>Pregunta</th></tr></thead><tbody>
<tr><td>B0 · Media</td><td>Ningún motivo</td><td>¿Superar una predicción constante de entrenamiento?</td></tr>
<tr><td>B1 · Ridge</td><td>Temporada ordinal</td><td>¿Explica la época parte de la valoración?</td></tr>
<tr><td><b>M12 · Elastic Net</b></td><td>Solo 12 familias de motivos</td><td>¿Hay capacidad predictiva pictórica lineal?</td></tr>
<tr><td>M11 · Random Forest</td><td>Los mismos motivos</td><td>¿Conviene capturar relaciones no lineales?</td></tr>
<tr><td>M12_CTX</td><td>Motivos y temporada</td><td>¿Añade contenido información al contexto?</td></tr>
</tbody></table></div>
<p><strong>Validación:</strong> una temporada completa sale del entrenamiento; se eligen parámetros dentro de los otros grupos y se predice la temporada retenida. Cada episodio recibe una sola predicción fuera de muestra por método. Ni su rating, ni votos, ni título participan en los modelos pictóricos.</p>
</section>
<section class="panel">
<h2>04 · Qué figuras leeremos al desbloquear</h2>
<div class="grid"><div><p class="tag">PENDIENTE</p><h3>¿A qué motivos se asocia la valoración?</h3><p>Forest plot de diferencias ajustadas, eje en puntos, cero = sin diferencia. Soporte e intervalo por motivo.</p></div>
<div><p class="tag">PENDIENTE</p><h3>¿Acertamos en episodios no vistos?</h3><p>Dispersión real vs predicho y diagonal identidad, errores y residuos. Sin puntos aún.</p></div>
<div><p class="tag">PENDIENTE</p><h3>¿Vale la pena el modelo?</h3><p>MAE (error absoluto medio), RMSE (raíz del error cuadrático medio), R², delta pareado con incertidumbre frente a B0 y B1. M12 exige mejora ≥0.10 puntos robusta.</p></div>
<div><p class="tag">PENDIENTE</p><h3>¿Qué aporta cada motivo?</h3><p>Coeficientes de Elastic Net y estabilidad de signo; cuánto empeora el error RF al permutar motivos en test. Colinealidad puede diluir importancia.</p></div></div>
<p>Prueba adversarial: retirar los tres ceros, cambiar etiquetas, sensibilidad a ≥10 y ≥25 votos y revisar temporadas donde el modelo pierde. Resultados nulos se conservan.</p>
</section>
<section class="panel"><h2>05 · Siguiente decisión</h2><p>Obtener permiso de uso/entrenamiento para el alcance ADL y aprobación de O1 (primera etapa de investigación). Descargar únicamente los archivos oficiales autorizados, validar cobertura y revisar pares. Si la puerta falla, detener modelos; si se supera, producir resultados y revisión humana. Publicar solo después de autorización separada.</p><p><a href="DATA_AUDIT.md">Auditoría</a> · <a href="README.md">Implementación y protocolo</a></p></section>
<footer>Fuente de conteos: CSV FiveThirtyEight fijado (CC BY 4.0 para etiquetas). SHA-256 <code>42045c8b8aaa8296095d6b294927fb9d0f73a57259f59b560c375844c0fe01cf</code>. Informe de diseño, no resultado científico. Sin imágenes de terceros.</footer>
</main></body></html>"""

if __name__=="__main__":
    (HERE/"report.html").write_text(render(),encoding="utf-8")
