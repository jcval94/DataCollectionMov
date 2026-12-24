"""Qué papel tiene cada receta en una combinación y qué reglas revisa `combinaciones.plan`.

Una combinación sale bien cuando en cada momento hay, como mucho, una cosa de cada papel:

  base         lo que no se ve como efecto: cortes, voz, color de todo el video (siempre se puede)
  puente       lo que une dos tomas o dos secciones: transiciones, voz antes de la imagen
  fondo        el texto que se adueña de toda la pantalla: oscurece, desenfoca o tapa el fondo
  rotulo       un texto o gráfico encima del video, sin tocar el fondo
  persona      efectos que recortan a la persona (silueta)
  enfasis      un golpe de cámara de un instante: zoom, punch in, sacudida
  tiempo       cambia la velocidad: cámara lenta, rampa, rebobinar, congelar
  fijo         lo que se queda mucho rato: barra de progreso, capítulo en esquina, marca de agua
  look         estilos de época o de error digital (VHS, CRT, glitch...)
  inserto      una foto o un clip que tapa toda la imagen mientras la voz sigue (T15)

Las cifras de abajo salen de lo que José calificó en las pruebas a ciegas (rondas 4 y 5: énfasis 0.25 s antes,
sonidos unos 9 dB bajo la voz, efectos de tiempo sólo sin voz) o son un criterio inicial para ajustar en las
siguientes pruebas (separación entre textos de fondo, respiro tras una transición).
"""

# ------------------------------------------------------------------------------------------- papeles
FONDO = {
    "texto.cita", "texto.frase_destacada", "texto.definicion_tarjeta", "texto.texto_con_video_dentro",
    "texto.explicador_lateral", "combinaciones.titulo_letras_raya", "texto.tipografia_cinetica",
}
ROTULO = {
    "texto.texto_linea_revela", "texto.titulo_seccion", "texto.lower_third", "texto.lista_animada",
    "texto.palabra_clave_pop", "texto.resaltador", "texto.grafico_animado", "texto.contador", "texto.callout_flecha",
    "texto.sticker_pop", "texto.burbuja_chat", "texto.notificacion", "texto.tachar_corregir", "texto.texto_3d",
    "texto.texto_desenfoque", "texto.texto_neon", "texto.texto_descifrar", "texto.texto_onda", "texto.texto_llenado",
    "texto.barra_busqueda", "texto.maquina_escribir", "texto.cuenta_regresiva", "texto.glitch_texto",
    "texto.etiqueta_sigue_cara", "texto.texto_en_superficie", "texto.intro_logo",
    "graficos.barras", "graficos.histograma", "graficos.linea", "graficos.area", "graficos.caja",
    "graficos.dispersion", "graficos.clustering", "graficos.ridgeline", "graficos.dona",
}
PERSONA = {
    "texto.texto_detras_persona", "efectos.cambiar_fondo", "efectos.clon", "efectos.contorno_brillante",
    "efectos.desenfoque_fondo", "efectos.doble_exposicion", "efectos.persona_color_fondo_bn", "efectos.recorte_sticker",
    "efectos.particulas", "encuadre.dolly_zoom", "color.reiluminar", "color.piel_suave",
}
ENFASIS = {"encuadre.zoom_enfasis", "encuadre.punch_in_alternado", "encuadre.temblor_camara", "efectos.pulso_al_ritmo",
           "encuadre.zoom_a_region"}
TIEMPO = {"encuadre.camara_lenta", "encuadre.rampa_velocidad", "efectos.rebobinar", "encuadre.congelar_cuadro",
          "cortes.acelerar_pausas", "cortes.timelapse"}
INSERTO = {"encuadre.insertar_medio"}
FIJO = {"texto.barra_progreso", "texto.capitulo_esquina", "canal.marca_de_agua", "encuadre.picture_in_picture"}
LOOK = {"efectos.vhs", "efectos.crt", "efectos.aberracion_cromatica", "efectos.estela", "efectos.duotono",
        "efectos.grano_pelicula", "efectos.blanco_y_negro_contraste", "efectos.barras_cine",
        "transiciones.glitch", "transiciones.estatica_tv", "transiciones.canales_rgb", "transiciones.pixelado",
        "transiciones.light_leak", "texto.glitch_texto", "texto.texto_neon"}
# looks por época: dos épocas en un video chocan; los de cine conviven con tus textos editoriales
LOOK_CINE = {"efectos.grano_pelicula", "efectos.barras_cine", "efectos.blanco_y_negro_contraste", "efectos.duotono",
             "transiciones.light_leak"}
LOOK_TV = {"efectos.vhs", "efectos.crt", "transiciones.estatica_tv"}
LOOK_DIGITAL = {"transiciones.glitch", "transiciones.canales_rgb", "transiciones.pixelado", "texto.glitch_texto",
                "efectos.aberracion_cromatica"}


def epoca(receta: str) -> str | None:
    for nombre, grupo in (("cine", LOOK_CINE), ("tv", LOOK_TV), ("digital", LOOK_DIGITAL)):
        if receta in grupo:
            return nombre
    return "otro" if receta in LOOK else None


# transiciones que se notan; las discretas (corte, smooth cut, fundidos, voz antes) no cuentan para el «vocabulario»
DISCRETAS = {"transiciones.corte_limpio_audio", "transiciones.smooth_cut", "transiciones.fundido_negro",
             "transiciones.fundido_cruzado", "transiciones.desenfoque", "transiciones.match_cut_cara",
             "cortes.voz_antes_del_clip", "cortes.l_cut"}
# looks que piden imagen limpia y editorial (los de la marca Señal y tus favoritas)
EDITORIAL = {"texto.cita", "texto.frase_destacada", "texto.definicion_tarjeta", "texto.texto_linea_revela",
             "texto.texto_con_video_dentro", "transiciones.tarjetas", "combinaciones.titulo_letras_raya"}


def papel(receta: str) -> str:
    if receta in INSERTO:
        return "inserto"
    if receta in FONDO:
        return "fondo"
    if receta in ROTULO:
        return "rotulo"
    if receta in PERSONA:
        return "persona"
    if receta in ENFASIS:
        return "enfasis"
    if receta in TIEMPO:
        return "tiempo"
    if receta in FIJO:
        return "fijo"
    if receta.startswith("transiciones.") or receta in ("cortes.voz_antes_del_clip", "cortes.l_cut"):
        return "puente"
    if receta in LOOK:
        return "look"
    return "base"


# ------------------------------------------------------------------------------- etapas (orden)
# El orden importa: los tiempos del plan se miden sobre el video ya cortado; el color va antes del texto para que
# el LUT no tiña el ámbar de la marca; el zoom va antes del texto para que no agrande las letras; los subtítulos
# van después de los textos para poder dejarles hueco; el volumen se mide al final.
ETAPAS = [
    ("1 cortes", lambda r: r.startswith("cortes.") and r not in TIEMPO and r not in ("cortes.voz_antes_del_clip", "cortes.l_cut")),
    ("2 voz", lambda r: r.startswith("audio.") and r not in ("audio.efectos_de_sonido", "audio.ducking_musica",
                                                              "audio.musica_a_medida", "audio.normalizar_volumen",
                                                              "audio.revisar_audio")),
    ("3 color", lambda r: r.startswith("color.") and r not in PERSONA),
    ("4 encuadre y tiempo", lambda r: r.startswith("encuadre.") and r not in PERSONA and r not in FIJO or r in TIEMPO
                                     or r in ENFASIS),
    ("5 persona y looks", lambda r: r in PERSONA and r != "texto.texto_detras_persona"
                                    or r.startswith("efectos.") and r not in FIJO),
    ("6 textos y gráficos", lambda r: r in FONDO or r in ROTULO or r == "texto.texto_detras_persona"),
    ("7 transiciones", lambda r: papel(r) == "puente"),
    ("8 subtítulos", lambda r: r.startswith("subtitulos.")),
    ("9 sonido y música", lambda r: r in ("audio.efectos_de_sonido", "audio.ducking_musica", "audio.musica_a_medida")),
    ("10 empaquetar", lambda r: r.startswith("canal.") or r in FIJO),
    ("11 volumen final", lambda r: r in ("audio.normalizar_volumen", "audio.revisar_audio") or r.startswith(("entrega.", "compactar."))),
]


def etapa(receta: str) -> tuple[int, str]:
    for k, (nombre, cumple) in enumerate(ETAPAS):
        if cumple(receta):
            return k, nombre
    return len(ETAPAS), "sin etapa (revisa a mano)"


# ----------------------------------------------------------------------------------- criterios
RESPIRO_TRAS_PUENTE = 0.35      # s entre que termina una transición y entra un texto
SEPARACION_FONDOS = 20.0        # s entre dos textos que se adueñan del fondo (criterio inicial)
SEPARACION_PUENTES = 6.0        # s entre dos transiciones vistosas
MAX_PUENTES_DISTINTOS = 2       # transiciones vistosas distintas en un video: más se siente sin estilo propio
MAX_FIJOS = 2                   # cosas fijas en pantalla a la vez
MARGEN_PALABRA = 0.05           # s: un corte o transición no cae a media palabra
