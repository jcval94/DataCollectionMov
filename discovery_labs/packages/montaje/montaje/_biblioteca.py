"""Biblioteca de combinaciones de efectos: qué recetas van juntas, en qué orden y con qué tiempos.

Cada combinación es una secuencia corta (de 1 a 20 s) para un momento del video. Los segundos de cada paso son
relativos al inicio de la combinación. `confianza`:
  confirmada  José eligió ese orden en la revisión a ciegas del 19 de diciembre (ver preferencias.json)
  alta   sale de lo que José calificó en las pruebas a ciegas o de una regla de edición muy asentada
  media  tiene sentido por las reglas de combinación, pero nadie la ha visto con su clip
  duda   el orden mismo está en duda: va a la revisión a ciegas (`orden_b` es la alternativa)

Nada de esto se ha renderizado todavía. `python -m montaje.biblioteca` la lista y convierte
cualquier combinación en un plan para `montaje.plan`.
"""


def P(receta, desde, dura, nota=""):
    return {"receta": receta, "desde": desde, "dura": dura, "nota": nota}


def C(id, nombre, momento, pasos, por_que, confianza="media", choca="", duda="", orden_b=None, formato="ambos"):
    if duda:
        confianza = "duda"
    return dict(id=id, nombre=nombre, momento=momento, pasos=pasos, por_que=por_que, confianza=confianza,
                choca=choca, duda=duda, orden_b=orden_b or [], formato=formato)


MOMENTOS = ["apertura", "sección", "explicar", "dato", "cita y frase", "persona", "ritmo", "tutorial", "humor",
            "historia", "cierre", "short", "base"]

COMBINACIONES = [
    # ------------------------------------------------------------------------------------------ apertura
    C("ap01", "Apertura con promesa", "apertura",
      [P("cortes.cold_open", 0, 10, "el momento más fuerte, cerrando en una pausa"),
       P("combinaciones.titulo_letras_raya", 10, 3.8, "tema en las letras, promesa bajo la raya"),
       P("audio.efectos_de_sonido", 12.9, 0.6, "whoosh suave cuando las letras crecen"),
       P("cortes.voz_antes_del_clip", 13.2, 0.6, "tu voz entra bajo el final del título"),
       P("texto.lower_third", 15.5, 3.5, "la primera vez que hablas a cámara")],
      "El gancho enseña la recompensa, el título nombra el tema y la voz une sin golpe.",
      "alta", choca="texto detrás de la persona en la misma apertura",
      duda="¿El gancho va antes o después del título?",
      orden_b=[P("combinaciones.titulo_letras_raya", 0, 3.8), P("cortes.cold_open", 3.8, 10),
               P("cortes.voz_antes_del_clip", 13.2, 0.6), P("texto.lower_third", 15.5, 3.5)]),
    C("ap02", "Título y voz: cómo entra tu voz", "apertura",
      [P("combinaciones.titulo_letras_raya", 0, 3.8), P("cortes.voz_antes_del_clip", 3.0, 0.8, "la voz arranca bajo el título"),
       P("texto.lower_third", 5.5, 3.5)],
      "La voz que se adelanta une el título con la primera frase sin un corte seco.",
      "duda", duda="¿Tu voz empieza bajo el título o justo después, con corte seco?",
      orden_b=[P("combinaciones.titulo_letras_raya", 0, 3.8), P("transiciones.corte_limpio_audio", 3.8, 0.1),
               P("texto.lower_third", 5.5, 3.5)]),
    C("ap03", "Apertura con montaje al ritmo", "apertura",
      [P("cortes.cortes_al_ritmo", 0, 6, "4 a 8 tomas, un cambio por golpe"),
       P("combinaciones.titulo_letras_raya", 6, 3.8, "el título cae en el golpe fuerte, con la animación de las secciones"),
       P("audio.ducking_musica", 9, 2, "la música baja cuando empiezas a hablar")],
      "El montaje crea energía y el título la remata en el golpe más fuerte.",
      "duda", duda="¿El montaje va antes del título o después?",
      orden_b=[P("combinaciones.titulo_letras_raya", 0, 3.8), P("cortes.cortes_al_ritmo", 3.8, 6),
               P("audio.ducking_musica", 9.8, 2)]),
    C("ap04", "Apertura con pregunta", "apertura",
      [P("texto.barra_busqueda", 0, 3, "la pregunta se escribe sola"),
       P("transiciones.zoom_transicion", 3, 0.5), P("texto.lower_third", 4.5, 3.5)],
      "La barra de búsqueda plantea la duda que el video resuelve; el zoom entra a tu respuesta.",
      choca="glitch o estática justo después"),
    C("ap05", "Apertura con logo corto", "apertura",
      [P("cortes.cold_open", 0, 8), P("canal.intro", 8, 2.4, "intro de la marca después del gancho"),
       P("texto.lower_third", 11, 3.5)],
      "La intro de marca va después del gancho para no perder a quien llega.", "alta",
      choca="intro antes del gancho: las intros largas bajan la retención"),
    C("ap06", "Apertura de dato", "apertura",
      [P("texto.contador", 0, 2.5, "la cifra que sorprende"), P("encuadre.zoom_enfasis", 2.75, 0.5),
       P("texto.texto_linea_revela", 4, 3.5, "qué significa la cifra")],
      "La cifra engancha y el título dice por qué importa.",
      choca="contador y título a la vez"),
    C("ap07", "Apertura con tu silueta", "apertura",
      [P("efectos.desenfoque_fondo", 0, 4.5), P("texto.texto_detras_persona", 0.4, 4, "el tema detrás de ti"),
       P("texto.lower_third", 5, 3.5)],
      "Tres planos de profundidad: fondo borroso, letras nítidas y tú delante.",
      choca="video dentro de letras en la misma apertura"),
    # ------------------------------------------------------------------------------------------ sección
    C("se01", "Cambio de sección con tarjetas", "sección",
      [P("transiciones.tarjetas", 0, 1.0, "en la pausa al final de la frase"),
       P("texto.texto_linea_revela", 1.4, 3.5, "«PARTE 2» y el tema, sobre toma tranquila")],
      "La tarjeta dice «cambiamos de pestaña» y la raya dice «esto es lo nuevo».", "alta",
      choca="texto que entra durante la transición",
      duda="¿El título va después de las tarjetas o antes, sobre la toma que se va?",
      orden_b=[P("texto.texto_linea_revela", 0, 3.5), P("transiciones.tarjetas", 3.5, 1.0)]),
    C("se02", "Sección por la palabra", "sección",
      [P("transiciones.zoom_por_letra", 0, 1.5, "el siguiente clip se ve dentro de la palabra")],
      "Hace en un gesto lo que haría la transición más el título.", "media",
      choca="un título encima o justo después"),
    C("se03", "Sección con número", "sección",
      [P("transiciones.desenfoque", 0, 0.6), P("combinaciones.titulo_letras_raya", 1.0, 3.8, "«PARTE 2» con el nombre abajo"),
       P("texto.capitulo_esquina", 4.8, 0, "se queda la etiqueta del capítulo")],
      "En tutoriales largos el número ayuda a ubicarse; la etiqueta queda como recordatorio.",
      choca="barra de progreso y etiqueta de capítulo a la vez"),
    C("se04", "Sección con la voz por delante", "sección",
      [P("cortes.voz_antes_del_clip", 0, 0.8, "la primera frase de la sección se oye antes"),
       P("transiciones.tarjetas", 0.8, 1.0), P("texto.texto_linea_revela", 2.2, 3.2)],
      "La voz anticipa el tema, la tarjeta lo confirma y la raya lo nombra.",
      choca="dos transiciones vistosas seguidas"),
    C("se05", "Sección de pausa", "sección",
      [P("transiciones.fundido_negro", 0, 0.8), P("texto.texto_linea_revela", 1.15, 3, "sobre negro"),
       P("transiciones.fundido_negro", 4.2, 0.6)],
      "El negro separa una parte grande, como un cambio de capítulo en un libro.",
      choca="usarlo en cada sección: pierde peso"),
    C("se06", "Sección por lugar", "sección",
      [P("transiciones.match_cut_cara", 0, 0.4, "tu cara no salta de sitio"),
       P("texto.lower_third", 1.0, 3, "dónde estás ahora")],
      "El match cut cambia de lugar sin sacudir; el rótulo dice dónde.",
      choca="whip pan encima del match cut"),
    # ------------------------------------------------------------------------------------------ explicar
    C("ex01", "Concepto nuevo: definir, mostrar, concluir", "explicar",
      [P("texto.definicion_tarjeta", 0, 5.5), P("graficos.histograma", 7, 9, "el término en tus datos"),
       P("texto.frase_destacada", 36, 3.5, "la idea que se queda, al menos 20 s después")],
      "Primero la palabra, luego la evidencia, al final la idea; ninguna se pisa.", "media",
      duda="¿Defines primero y muestras después, o muestras el dato y luego lo nombras?",
      orden_b=[P("graficos.histograma", 0, 9), P("texto.definicion_tarjeta", 11, 5.5),
               P("texto.frase_destacada", 38, 3.5)]),
    C("ex02", "Explicador lateral con gráfico", "explicar",
      [P("graficos.barras", 0, 8, "hecho con --solo-capa, entra como medio del explicador"),
       P("texto.explicador_lateral", 0, 10, "te corres a un lado y el gráfico ocupa el otro")],
      "Sigues a cuadro mientras el gráfico explica; la cara mantiene la conexión.",
      choca="subtítulos quemados encima del gráfico"),
    C("ex03", "Lista que se arma", "explicar",
      [P("texto.lista_animada", 0, 8, "cada punto cuando lo dices"), P("encuadre.zoom_lento", 0, 8)],
      "El zoom lento mantiene viva la toma mientras la lista ordena las ideas.",
      choca="punch in en cada punto: dos movimientos por idea"),
    C("ex04", "Mito y realidad", "explicar",
      [P("texto.tachar_corregir", 0, 3.5, "la idea falsa se tacha y salta la correcta"),
       P("audio.efectos_de_sonido", 1.2, 0.3, "un trazo de marcador, muy bajo")],
      "Ver la idea vieja tachada fija mejor la nueva.",
      choca="glitch para marcar el error"),
    C("ex05", "Foto con fuente", "explicar",
      [P("encuadre.ken_burns", 0, 6, "la foto se mueve despacio"), P("texto.lower_third", 0.8, 4, "de dónde sale")],
      "La foto se mueve, la fuente da confianza; la cara puede esperar.",
      choca="parallax y Ken Burns en la misma foto"),
    C("ex06", "Detalle en pantalla", "explicar",
      [P("encuadre.zoom_a_region", 0, 4, "acerca la celda o el botón"), P("texto.resaltador", 1.2, 2.5)],
      "El zoom lleva el ojo y el marcador confirma qué mirar.",
      choca="flecha, círculo y marcador a la vez"),
    C("ex07", "Proceso largo en segundos", "explicar",
      [P("cortes.timelapse", 0, 12), P("texto.contador", 0, 12, "minutos que pasan"), P("audio.ducking_musica", 0, 12)],
      "El contador da la escala de tiempo que el timelapse esconde.",
      choca="voz encima del timelapse"),
    C("ex08", "Comparar dos cosas", "explicar",
      [P("encuadre.pantalla_dividida", 0, 6), P("texto.lower_third", 0.5, 4, "una etiqueta por lado")],
      "Lado a lado se compara sin tener que recordar.",
      choca="transición vistosa para entrar a la pantalla dividida"),
    C("ex09", "Antes y después", "explicar",
      [P("transiciones.barrido", 0, 1.2, "lento, de izquierda a derecha"), P("texto.palabra_clave_pop", 1.6, 1.2, "«después», cuando el barrido termina")],
      "El barrido es el gesto natural de comparar.", "alta"),
    # ------------------------------------------------------------------------------------------ dato
    C("da01", "Dato fuerte", "dato",
      [P("encuadre.zoom_enfasis", 0, 0.5, "0.25 s antes de la cifra"), P("texto.contador", 0.25, 2),
       P("audio.efectos_de_sonido", 0.25, 0.3, "impacto suave, 9 dB bajo la voz")],
      "El zoom prepara, la cifra confirma y el sonido marca, en el mismo golpe.", "alta",
      duda="¿El zoom va antes de la cifra o cuando la cifra termina de contar?",
      orden_b=[P("texto.contador", 0, 2), P("encuadre.zoom_enfasis", 2.0, 0.5), P("audio.efectos_de_sonido", 2.0, 0.3)]),
    C("da02", "Gráfico y su conclusión", "dato",
      [P("graficos.linea", 0, 8), P("texto.palabra_clave_pop", 8.6, 1.2, "la conclusión en una palabra")],
      "El gráfico muestra, la palabra dice qué ver.", choca="frase destacada justo después del gráfico"),
    C("da03", "Proporción", "dato",
      [P("graficos.dona", 0, 6), P("encuadre.zoom_lento", 0, 6)],
      "La dona se entiende sola; el zoom lento le da vida a la toma de fondo.",
      choca="dona sobre una toma con mucho movimiento"),
    C("da04", "Datos que se agrupan", "dato",
      [P("graficos.clustering", 0, 10), P("texto.frase_destacada", 30, 3, "qué grupos encontraste")],
      "El clustering en vivo es largo; la frase resume después, con aire.",
      choca="clustering seguido de otro gráfico largo"),
    C("da05", "Cifra sobre tu cara", "dato",
      [P("encuadre.zoom_enfasis", 0, 0.5), P("texto.palabra_clave_pop", 0.25, 1.2)],
      "El golpe corto remata la frase sin sacarte de cuadro.", "alta",
      choca="usarlo más de una vez por minuto"),
    # ------------------------------------------------------------------------------------------ cita y frase
    C("ci01", "Cita de otra persona", "cita y frase",
      [P("texto.cita", 0.3, 4.5, "entra en la pausa tras «como dijo…»"),
       P("audio.ducking_musica", 0, 5, "la música baja más"),
       P("subtitulos.subtitulos_con_huecos", 0, 5, "sin subtítulos mientras dura")],
      "El silencio relativo le da peso y la cita queda como única protagonista.", "media",
      duda="¿La anuncias antes con tu voz o aparece primero y luego la comentas?",
      orden_b=[P("texto.cita", 0, 4.5), P("audio.ducking_musica", 0, 5), P("subtitulos.subtitulos_con_huecos", 0, 5)]),
    C("ci02", "Idea central escrita", "cita y frase",
      [P("texto.frase_destacada", 0, 3.5, "palabra por palabra al decirla")],
      "Dicha y escrita a la vez, la idea entra por dos lados.", "media",
      duda="¿La frase aparece mientras la dices o justo después, en silencio?",
      orden_b=[P("texto.frase_destacada", 3.5, 3.5, "después de decirla, sin voz")]),
    C("ci03", "Frase con fondo de definición", "cita y frase",
      [P("texto.definicion_tarjeta", 0, 5.5, "con una foto que ilustra")],
      "Para un término que es la tesis del video, la foto lo vuelve memorable.",
      choca="cita o frase destacada en los 20 s siguientes"),
    C("ci04", "Frase en profundidad", "cita y frase",
      [P("efectos.desenfoque_fondo", 0, 4), P("texto.texto_detras_persona", 0.3, 3.5, "una o dos palabras")],
      "La frase corta detrás de ti se ve de revista; tú sigues hablando a cámara.",
      choca="frase larga detrás de la persona: no se lee"),
    C("ci05", "Pregunta al público", "cita y frase",
      [P("texto.burbuja_chat", 0, 4, "la pregunta de un seguidor"), P("encuadre.zoom_lento", 0, 4)],
      "La burbuja hace el video conversacional.", choca="notificación y burbuja juntas"),
    # ------------------------------------------------------------------------------------------ persona
    C("pe01", "Profundidad con tu silueta", "persona",
      [P("efectos.desenfoque_fondo", 0, 4.5), P("texto.texto_detras_persona", 0.4, 4)],
      "Las dos usan el mismo recorte, así que el borde coincide.", "media",
      duda="¿El desenfoque entra primero y luego el texto, o los dos a la vez?",
      orden_b=[P("efectos.desenfoque_fondo", 0, 4.5), P("texto.texto_detras_persona", 0, 4.5)]),
    C("pe02", "Presentarte", "persona",
      [P("encuadre.congelar_cuadro", 0, 2, "en una expresión clara, al terminar una frase"),
       P("texto.lower_third", 0.2, 1.8)],
      "El cuadro quieto deja leer el nombre sin competir con tu movimiento.",
      choca="contorno brillante encima del congelado"),
    C("pe03", "Momento de revelación", "persona",
      [P("efectos.persona_color_fondo_bn", 0, 3.5, "el fondo pierde color"), P("encuadre.zoom_lento", 0, 3.5)],
      "El color te separa del mundo en el momento clave.",
      choca="persona a color con un look teal y naranja"),
    C("pe04", "Dos de ti", "persona",
      [P("efectos.clon", 0, 6), P("texto.etiqueta_sigue_cara", 0.5, 3, "«yo escéptico»")],
      "La etiqueta dice quién es cada uno.", choca="clon con cámara en mano"),
    C("pe05", "Cambio de lugar con la persona delante", "persona",
      [P("transiciones.revelado_persona", 0, 1.0), P("texto.lower_third", 1.5, 3, "dónde estás")],
      "Tú te quedas y el mundo cambia; el rótulo lo confirma.", "alta",
      choca="rótulo durante el revelado"),
    C("pe06", "Sticker de reacción", "persona",
      [P("efectos.recorte_sticker", 0, 2.5), P("texto.sticker_pop", 0.3, 2)],
      "Humor ligero: tú y una pegatina, una sola vez.", choca="más de un sticker por minuto"),
    # ------------------------------------------------------------------------------------------ ritmo
    C("ri01", "Montaje con música", "ritmo",
      [P("cortes.cortes_al_ritmo", 0, 8), P("audio.musica_a_medida", 0, 8), P("efectos.pulso_al_ritmo", 6, 2, "sólo los últimos golpes")],
      "Cortes en el golpe y un pulso al final para rematar.", "alta",
      choca="pulso en todos los golpes: cansa la vista"),
    C("ri02", "Saltos disimulados", "ritmo",
      [P("encuadre.punch_in_alternado", 0, 30, "un acercamiento en cada corte")],
      "Simula dos cámaras con una; no se nota el salto.", "alta",
      choca="smooth cut en el mismo corte"),
    C("ri03", "Pausa acelerada", "ritmo",
      [P("cortes.acelerar_pausas", 0, 4), P("audio.efectos_de_sonido", 0, 0.3, "un riser corto, muy bajo")],
      "En pantalla, acelerar en vez de cortar conserva el contexto.",
      choca="acelerar mientras hablas"),
    C("ri04", "Golpe con impacto", "ritmo",
      [P("transiciones.impacto", 0, 0.3), P("audio.efectos_de_sonido", 0, 0.3, "impacto")],
      "El corte seco con empujón y sonido marca un cambio de energía.",
      choca="impacto y temblor de cámara juntos"),
    # ------------------------------------------------------------------------------------------ tutorial
    C("tu01", "Paso de tutorial", "tutorial",
      [P("encuadre.picture_in_picture", 0, 20), P("encuadre.zoom_a_region", 4, 4), P("texto.callout_flecha", 4.8, 3)],
      "Tu cara en la esquina, la pantalla grande y la flecha donde importa.",
      choca="barra de progreso, capítulo y cara en esquina a la vez"),
    C("tu02", "Espera en pantalla", "tutorial",
      [P("cortes.pantalla_quieta", 0, 10), P("texto.contador", 0, 2, "cuánto se saltó")],
      "Se ahorra la espera y se dice cuánto tiempo pasó.", "alta"),
    C("tu03", "Datos privados", "tutorial",
      [P("efectos.desenfocar_region", 0, 10), P("efectos.ocultar_caras", 0, 10)],
      "Proteger datos y caras de terceros en la misma pasada.", "alta"),
    C("tu04", "Pasos en tarjetas", "tutorial",
      [P("transiciones.tarjetas", 0, 1.0), P("combinaciones.titulo_letras_raya", 1.4, 3.8, "«PASO 2», la animación de siempre")],
      "Cada paso como pestaña nueva: fácil de seguir.",
      choca="cambiar de transición entre pasos"),
    # ------------------------------------------------------------------------------------------ humor
    C("hu01", "Rebobinar y repetir", "humor",
      [P("efectos.rebobinar", 0, 1.5, "sin voz"), P("texto.sticker_pop", 1.6, 1.5, "«otra vez»")],
      "El rebobinado se lee como chiste; el sticker lo confirma.",
      choca="rebobinar mientras alguien habla"),
    C("hu02", "Congelar con rótulo", "humor",
      [P("encuadre.congelar_cuadro", 0, 2), P("texto.etiqueta_sigue_cara", 0.2, 1.8),
       P("audio.efectos_de_sonido", 0, 0.3, "pop")],
      "La pausa da tiempo al chiste escrito.", choca="congelar a media palabra"),
    C("hu03", "Zoom dramático", "humor",
      [P("encuadre.dolly_zoom", 0, 2.5), P("audio.efectos_de_sonido", 0, 2.5, "riser")],
      "Vértigo exagerado para una falsa revelación.", choca="dolly con texto encima"),
    # ------------------------------------------------------------------------------------------ historia
    C("hi01", "Recuerdo", "historia",
      [P("transiciones.fundido_cruzado", 0, 0.8), P("efectos.blanco_y_negro_contraste", 0.8, 8),
       P("efectos.grano_pelicula", 0.8, 8)],
      "El blanco y negro con grano dice «esto pasó antes» sin decirlo.",
      choca="VHS y grano juntos: dos épocas"),
    C("hi02", "Foto con profundidad", "historia",
      [P("encuadre.parallax_25d", 0, 5), P("audio.ducking_musica", 0, 5)],
      "La foto quieta se vuelve escena; la música sube un poco.", choca="texto grande sobre el parallax"),
    C("hi03", "Tramo de cine", "historia",
      [P("efectos.barras_cine", 0, 10), P("color.look_pelicula", 0, 10), P("encuadre.zoom_lento", 0, 10)],
      "Barras, look y movimiento lento cambian el tono a relato.",
      choca="barras de cine con subtítulos abajo"),
    # ------------------------------------------------------------------------------------------ cierre
    C("cr01", "Cierre con conclusión", "cierre",
      [P("texto.frase_destacada", 0, 3.5, "la conclusión"), P("transiciones.fundido_negro", 3.8, 0.8),
       P("canal.pantalla_final", 4.6, 20)],
      "La última idea escrita es la que se recuerda; el fundido separa el contenido de la invitación.", "media",
      duda="¿La conclusión va antes del fundido o sobre el negro?",
      orden_b=[P("transiciones.fundido_negro", 0, 0.8), P("texto.frase_destacada", 1.15, 3.5, "sobre negro"),
               P("canal.pantalla_final", 4.6, 20)]),
    C("cr02", "Cierre con pregunta", "cierre",
      [P("texto.burbuja_chat", 0, 3.5, "la pregunta para comentarios"), P("canal.pantalla_final", 4, 20)],
      "Pedir una respuesta concreta antes de la pantalla final.", choca="dos llamadas a la acción a la vez"),
    C("cr03", "Cierre de marca", "cierre",
      [P("canal.empaquetar", 0, 0, "intro, marca de agua y final en un paso")],
      "Todas las piezas de la marca en su sitio y fuera de la intro y el final.", "alta"),
    # ------------------------------------------------------------------------------------------ short
    C("sh01", "Short con gancho escrito", "short",
      [P("texto.frase_destacada", 0, 2.5, "el gancho en grande, sin subtítulos"),
       P("subtitulos.subtitulos_shorts", 2.5, 40, "desde que termina el gancho")],
      "El gancho grande detiene el dedo; los subtítulos sostienen el resto.", "media",
      duda="¿Gancho grande sin subtítulos al inicio, o subtítulos desde el primer segundo?",
      orden_b=[P("subtitulos.subtitulos_shorts", 0, 42.5), P("texto.palabra_clave_pop", 0.3, 1.5, "gancho en chico")],
      formato="vertical"),
    C("sh02", "Short desde un video largo", "short",
      [P("entrega.tramos_shorts", 0, 0), P("entrega.short_desde_horizontal", 0, 45),
       P("encuadre.reencuadre_vertical", 0, 45), P("subtitulos.subtitulos_shorts", 0, 45)],
      "Elegir el tramo, reencuadrar con tu cara y subtitular: el camino completo.", "alta", formato="vertical"),
    C("sh03", "Short con fondo desenfocado", "short",
      [P("encuadre.fondo_desenfocado_vertical", 0, 45), P("subtitulos.subtitulos_karaoke", 0, 45)],
      "Cuando no hay cara que seguir, el horizontal entero sobre su propio fondo.", formato="vertical"),
    # ------------------------------------------------------------------------------------------ base (todo el video)
    C("ba01", "Voz limpia", "base",
      [P("audio.reducir_ruido", 0, 0), P("audio.quitar_clics", 0, 0), P("audio.cadena_voz", 0, 0),
       P("audio.de_esser", 0, 0), P("audio.room_tone", 0, 0)],
      "Ruido primero, luego forma; el room tone tapa los silencios de los cortes.", "alta",
      choca="comprimir antes de quitar ruido: el ruido sube"),
    C("ba02", "Color parejo", "base",
      [P("color.balance_blancos_auto", 0, 0), P("color.exposicion_auto", 0, 0), P("color.igualar_tomas", 0, 0),
       P("color.look_desde_referencia", 0, 0, "un solo look en todo el video"), P("efectos.vineta", 0, 0)],
      "Corregir, igualar y sólo al final dar el look.", "alta",
      choca="el look antes de corregir el balance"),
    C("ba03", "Cortes limpios", "base",
      [P("cortes.silencios", 0, 0), P("cortes.muletillas", 0, 0), P("cortes.repeticiones", 0, 0),
       P("transiciones.corte_limpio_audio", 0, 0, "microfundidos en cada corte")],
      "Quitar lo que sobra y que ningún corte chasquee.", "alta"),
    C("ba04", "Final técnico", "base",
      [P("audio.ducking_musica", 0, 0), P("audio.normalizar_volumen", 0, 0), P("audio.revisar_audio", 0, 0),
       P("entrega.qc_video", 0, 0), P("entrega.render_youtube", 0, 0)],
      "El volumen se mide al final, con la música ya mezclada.", "alta"),
    C("ba05", "Subtítulos que conviven con los textos", "base",
      [P("subtitulos.srt_desde_palabras", 0, 0), P("subtitulos.subtitulos_con_huecos", 0, 0),
       P("subtitulos.quemar_subtitulos", 0, 0)],
      "Los subtítulos se apagan donde hay un texto grande.", "media"),
    # ------------------------------------------------------------------------------------------ más dudas
    C("so01", "Whoosh y transición", "ritmo",
      [P("audio.efectos_de_sonido", -0.15, 0.5, "el whoosh empieza un poco antes del corte"), P("transiciones.tarjetas", 0, 1.0)],
      "Un sonido que arranca antes anticipa el cambio, como la voz en un J-cut.", "media",
      duda="¿El whoosh empieza antes de la transición o justo en su centro?",
      orden_b=[P("transiciones.tarjetas", 0, 1.0), P("audio.efectos_de_sonido", 0.35, 0.5, "centrado")]),
    # ------------------------------------------------------------------------- nuevas, de las notas de la revisión
    C("ap08", "Apertura como primera sección", "apertura",
      [P("cortes.cold_open", 0, 8, "el momento más fuerte"),
       P("cortes.cortes_al_ritmo", 8, 5, "un medio distinto del tema en cada golpe"),
       P("combinaciones.titulo_letras_raya", 13, 3.8, "la misma animación que las demás secciones"),
       P("cortes.voz_antes_del_clip", 16.2, 0.8, "tu voz antes de que aparezcas"),
       P("texto.lower_third", 18.5, 3.5)],
      "Junta lo que elegiste: empezar fuerte, el montaje como introducción y el título como primera sección.",
      "media", choca="un montaje que repite el mismo medio en dos golpes"),
    C("se07", "Sección con la animación de la apertura", "sección",
      [P("transiciones.tarjetas", 0, 1.0, "en la pausa al final de la frase"),
       P("combinaciones.titulo_letras_raya", 1.4, 3.8, "igual que el título de la apertura, con b-roll del tema")],
      "Cada sección se abre igual que la apertura, así el video se siente de una pieza.", "media",
      choca="cambiar la animación del título entre secciones"),
    C("ex10", "Explicación larga y nombre al final", "explicar",
      [P("texto.explicador_lateral", 0, 60, "la explicación con tus gráficos y clips, el tiempo que necesite"),
       P("graficos.barras", 5, 20, "como medio del explicador"),
       P("texto.definicion_tarjeta", 62, 5.5, "el nombre del concepto, con la tarjeta de siempre")],
      "Primero entiendes la idea con ejemplos; el nombre llega cuando ya sabes qué nombra.", "media",
      choca="la tarjeta de definición antes de la explicación"),
]


# ------------------------------------------------------------------ lo que José eligió en la revisión a ciegas
# eligio: "pasos" (el orden de la biblioteca), "orden_b" (la alternativa), "da_igual" o "segun_guion".
REVISION = {
    "ap01": ("pasos", "Hay que comenzar fuerte; más que un título, es una primera sección, y las demás secciones usan la misma animación."),
    "ap02": ("pasos", "Me gusta el efecto de mi voz antes de que yo aparezca."),
    "ap03": ("pasos", "Muy bien como introducción; en cada cambio, un medio de fondo distinto y sobre el tema."),
    "se01": ("pasos", "Me encantó como transición de cambio de sección."),
    "ex01": ("orden_b", "Primero explicar y luego dar el nombre; en formato largo; mantener cómo se muestra el nombre."),
    "da01": ("pasos", "Sin duda."),
    "ci01": ("segun_guion", "Depende de lo que diga el guion: conservar las dos."),
    "ci02": ("pasos", "La otra es redundante."),
    "pe01": ("orden_b", ""),
    "cr01": ("orden_b", ""),
    "sh01": ("pasos", ""),
    "so01": ("da_igual", ""),
}
FECHA_REVISION = "2026-12-19"


def _aplicar_revision():
    for c in COMBINACIONES:
        r = REVISION.get(c["id"])
        if not r:
            continue
        eligio, nota = r
        c["revision"] = {"eligio": eligio, "nota": nota, "fecha": FECHA_REVISION}
        c["confianza"] = "confirmada"
        if eligio == "orden_b":
            c["pasos"], c["orden_b"] = c["orden_b"], c["pasos"]   # lo elegido queda como orden principal
        if eligio in ("pasos", "orden_b"):
            c["duda"], c["orden_b"] = "", []


_aplicar_revision()

# cambios de contenido que pidió en sus notas (además del orden)
por_id_ = {c["id"]: c for c in COMBINACIONES}
por_id_["ex01"].update(nombre="Concepto nuevo: explicar, luego nombrar", formato="largo",
                       por_que="Primero la explicación con tus datos, al final el nombre con la tarjeta de definición.")
por_id_["pe01"].update(por_que="Desenfoque y letras entran juntos; las dos usan el mismo recorte, así que el borde coincide.")
por_id_["cr01"].update(por_que="El negro separa el contenido del final y la conclusión queda sola, sin nada que compita.")
por_id_["ci01"].update(duda="Según el guion: si la anuncias («como dijo…»), la cita entra después; si no, va primero.")
por_id_["so01"].update(duda="Da igual: el whoosh puede ir antes o en medio de la transición.")
por_id_["ap03"]["pasos"][0]["nota"] = "4 a 8 tomas, un medio distinto del tema en cada golpe"


def por_id(id):
    return next(c for c in COMBINACIONES if c["id"] == id)


def dudas():
    return [c for c in COMBINACIONES if c["confianza"] == "duda"]


def recetas_usadas():
    return sorted({p["receta"] for c in COMBINACIONES for p in c["pasos"]})
