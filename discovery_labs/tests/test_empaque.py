"""Títulos y miniaturas: reglas, votación a ciegas, dibujo y el proceso completo con un episodio inventado. Sin red ni modelos."""

import contextlib
import io
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAQUETE = ROOT / "discovery_labs/packages/empaque"
EJEMPLO = PAQUETE / "ejemplos/inventado"
sys.path.insert(0, str(PAQUETE))

import empaque  # noqa: E402
from adl_empaque import dibujo, entrada, pedidos, proceso, reglas, votacion  # noqa: E402
from adl_empaque.comun import ErrorEmpaque, canonico, escribir_json, huella, leer_json  # noqa: E402
from adl_empaque.dibujo import letra, medir, motivos  # noqa: E402

CON_CONVERSOR = unittest.skipUnless(medir.conversor(), "falta rsvg-convert o Chrome")
VISIBLES = ("elegidos", "origen", "sistema", "linea base", '"a1"', '"b1"')


class Base(unittest.TestCase):
    bocetos = None  # se dibujan una vez y las demás pruebas los reutilizan

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.d = Path(d.name)

    def carpeta(self, nombre="ep", hasta="propuestas"):
        c = self.d / nombre
        entrada.congelar(EJEMPLO / "guion.md", c, EJEMPLO / "ficha.json", episodio=nombre)
        for n in ("propuestas.json", "base.json", "bocetos.json"):
            shutil.copyfile(EJEMPLO / n, c / n)
        if Base.bocetos is None and medir.conversor():
            proceso.revisar_titulos(c)
            dibujo.bocetar(c)
            Base.bocetos = tempfile.TemporaryDirectory()
            unittest.addModuleCleanup(Base.bocetos.cleanup)
            shutil.copytree(c / "bocetos", Base.bocetos.name, dirs_exist_ok=True)
        elif Base.bocetos:
            shutil.copytree(Base.bocetos.name, c / "bocetos")
        if hasta != "propuestas":
            proceso.seguir(c)
            self.votar(c, "titulos")
            for n in ("fichas.json", "lecturas.json", "rubrica.json"):
                shutil.copyfile(EJEMPLO / n, c / n)
        return c

    def votar(self, c, ronda, origen="sistema", **cambios):
        clave = leer_json(c / f"clave_{ronda}.json")
        pid = origen if origen == "ninguna" else next(k for k, v in clave["piezas"].items() if v["id"] in {"sistema": ("a1", "m-a"), "base": ("b1", "m-senal")}[origen])
        votos = {"votos": {k: {"clic": "si", "nota": 7} for k in clave["piezas"]}, "eleccion": {clave["episodio"]: {"pieza": pid}}, **cambios}
        escribir_json(c / f"votos_{ronda}.json", votos)
        return pid

    def par(self, **cambios):
        return {**leer_json(EJEMPLO / "propuestas.json")["pares"][0], **cambios}

    def errores(self, modo="afirmacion", reales=(), **cambios):
        c = self.d / "r"
        entrada.congelar(EJEMPLO / "guion.md", c, EJEMPLO / "ficha.json", modo=modo)
        e, g = entrada.abrir(c)
        return " | ".join(reglas.revisar(e, g, [self.par(**cambios)], reales)[0]["errores"])


class Reglas(Base):
    def test_el_ejemplo_pasa(self):
        self.assertEqual(self.errores(), "")

    def test_lo_que_se_rechaza(self):
        casos = {
            "tiene que medir menos de 60": dict(titulo="Lanza una moneda y no mires el resultado hasta que termine este mes"),
            "van de 1 a 4": dict(texto="YA LO SABÍAS DESDE ANTES"),
            "repite el título": dict(texto="LA MONEDA"),
            "etiqueta interna: «repackage_idea»": dict(titulo="Una moneda y repackage_idea"),
            "etiqueta interna: «{tema}»": dict(titulo="Lo que nadie vio de {tema} y su moneda"),
            "cliché": dict(titulo="No vas a creer lo que hizo esta moneda"),
            "P07 no permite «nunca»": dict(titulo="Nunca lances una moneda para decidir"),
            "mayúsculas de grito": dict(titulo="Esta moneda DECIDE por ti"),
            "la cifra 88 no está": dict(texto="88 VECES"),
            "veto del episodio": dict(titulo="Una apuesta con una sola moneda"),
            "línea que paga la promesa no está": dict(linea_pago="Marta ganó mucho dinero."),
            "línea de apertura no está": dict(linea_apertura="Había una vez."),
            "hasta el segundo": dict(linea_apertura="Salió sopa."),
            "faltan campos: aporta": dict(aporta=" "),
        }
        for esperado, cambio in casos.items():
            with self.subTest(esperado):
                self.assertIn(esperado, self.errores(**cambio))

    def test_solo_preguntas_antes_de_aprobar(self):
        self.assertIn("solo admite preguntas", self.errores(modo="pregunta"))
        self.assertIn("solo admite preguntas", self.errores(modo="pregunta", titulo="¿Y si la moneda ya sabía?"))
        self.assertEqual(self.errores(modo="pregunta", titulo="¿Y si la moneda ya sabía?", texto="¿Y TÚ?"), "")

    def test_un_decimal_es_una_palabra(self):
        self.assertNotIn("van de 1 a 4", self.errores(texto="DE 98 A 12.7"))

    def test_copia_de_un_titulo_publicado(self):
        self.assertIn("título publicado", self.errores(reales=[("Lanza una moneda y no mires el resultado!", "Otro canal")]))

    def test_la_lista_de_p07_es_una_sola(self):
        self.assertIn("garantiza", reglas.palabras_p07())

    def test_angulos_repetidos(self):
        pares = leer_json(EJEMPLO / "propuestas.json")["pares"]
        self.assertEqual(reglas.revisar_angulos(pares), [])
        self.assertTrue(reglas.revisar_angulos(pares[:5]))
        copia = [*pares[:5], {**pares[0], "id": "a6"}]
        self.assertIn("misma pregunta", " ".join(reglas.revisar_angulos(copia)))

    def test_la_base_rota_de_ytb_history_no_pasa(self):
        for titulo in ("Una mejor forma de explicar repackage_idea", "tema clave: tendencia o ruido, qué vigilar", "Cómo entender create_evergreen sin complicarte"):
            with self.subTest(titulo):
                self.assertTrue(self.errores(titulo=titulo))


class Entrada(Base):
    def test_guion_cambiado(self):
        g = self.d / "guion.md"
        g.write_text((EJEMPLO / "guion.md").read_text("utf-8") + "\n", "utf-8")
        ficha = self.d / "f.json"
        escribir_json(ficha, {**leer_json(EJEMPLO / "ficha.json"), "sha256": huella((EJEMPLO / "guion.md").read_bytes())})
        with self.assertRaisesRegex(ErrorEmpaque, "cambió"):
            entrada.congelar(g, self.d / "x", ficha)
        c = self.carpeta()
        (c / "guion.md").write_text("otro", "utf-8")
        with self.assertRaisesRegex(ErrorEmpaque, "cambió"):
            entrada.abrir(c)

    def test_con_borradores_solo_preguntas(self):
        g = self.d / "guion.md"
        g.write_text((EJEMPLO / "guion.md").read_text("utf-8").replace("estado: verificado", "estado: borrador"), "utf-8")
        self.assertEqual(entrada.congelar(g, self.d / "x")["modo"], "pregunta")

    def test_texto_suelto_y_plan_de_noticias(self):
        t, plan = self.d / "script.txt", self.d / "plan.json"
        t.write_text("Ana llega tarde.\n\nLuis ya no está.\n", "utf-8")
        escribir_json(plan, {"claim_ledger": [{"prohibited_claims": ["Decir que siempre falla."]}]})
        e = entrada.congelar(t, self.d / "x", plan=plan)
        self.assertEqual((e["modo"], e["cuidados"]), ("pregunta", ["Decir que siempre falla."]))
        self.assertEqual(len(entrada.abrir(self.d / "x")[1].escenas), 2)

    def test_pilotos(self):
        for ruta in (PAQUETE / "pilotos").glob("*.json"):
            p = leer_json(ruta)
            self.assertRegex(p["sha256"], r"^[0-9a-f]{64}$")
            self.assertIn(p["modo"], entrada.MODOS)
            for v in p["vetos"]:
                re.compile(v["patron"])
            if p["repo"].endswith("DataCollectionMov"):
                self.assertEqual(p["sha256"], huella((ROOT / p["ruta"]).read_bytes()), "el guion cambió: revisa la ficha del piloto")


@CON_CONVERSOR
class Votacion(Base):
    def test_la_pagina_no_delata_el_origen(self):
        a, b = self.carpeta("uno"), self.carpeta("dos")
        for c in (a, b):
            proceso.revisar_titulos(c)
        huellas = votacion.armar([a, b], "titulos", self.d / "pagina", semilla=5)
        html = (self.d / "pagina/index.html").read_text("utf-8")
        for pista in VISIBLES:
            self.assertNotIn(pista, html)
        datos = json.loads(re.search(r'id="datos">(.*?)</script>', html, re.S)[1])
        self.assertEqual([len(e["piezas"]) for e in datos["episodios"]], [5, 5])
        self.assertEqual({frozenset(p) for e in datos["episodios"] for p in e["piezas"]}, {frozenset(("id", "titulo", "texto", "imagen"))})
        for p in (p for e in datos["episodios"] for p in e["piezas"]):
            self.assertEqual(p["imagen"], f"{p['id']}.jpg")
            self.assertTrue((self.d / "pagina" / p["imagen"]).is_file(), "cada título lleva su imagen")
        self.assertEqual(huellas["uno"], huella(canonico(leer_json(a / "clave_titulos.json"))))
        with self.assertRaisesRegex(ErrorEmpaque, "ya tiene una votación"):
            votacion.armar([a], "titulos", self.d / "otra")
        votacion.armar([a], "titulos", self.d / "otra", rehacer=True)
        self.assertEqual(len(list(a.glob("clave_titulos_*.json"))), 1)

    def test_no_se_vota_un_titulo_sin_imagen(self):
        c = self.carpeta()
        proceso.revisar_titulos(c)
        r = leer_json(c / "bocetos/bocetos.json")
        r["piezas"][0]["errores"] = ["no se lee"]
        escribir_json(c / "bocetos/bocetos.json", r)
        with self.assertRaisesRegex(ErrorEmpaque, "sin imagen o con errores: a1"):
            votacion.armar([c], "titulos", self.d / "pagina")

    def test_votos_como_salen_de_la_base(self):
        c = self.carpeta()
        proceso.seguir(c)
        pid = next(iter(leer_json(c / "clave_titulos.json")["piezas"]))
        escribir_json(c / "votos_titulos.json", {"votos": {"docs": [{"id": pid, "data": {"clic": "no", "nota": 0}, "version": 1}], "nextCursor": ""},
                                                 "eleccion": [{"id": "ep", "data": {"pieza": pid, "motivo": "me gusta"}}]})
        r = votacion.abrir_votos(c, "titulos")
        votada = next(v for v in r["votos"] if v["pieza"] == pid)
        self.assertEqual((votada["clic"], votada["nota"], r["motivo"]), ("no", 0, "me gusta"))
        self.assertEqual(sum(v["nota"] is None for v in r["votos"]), 4, "lo que JC no contestó se queda vacío")

    def test_votos_que_no_valen(self):
        c = self.carpeta()
        proceso.seguir(c)
        for cambio, esperado in ((dict(eleccion={}), "todavía no elige"), (dict(eleccion={"ep": {"pieza": "pzzz"}}), "no es de esta votación")):
            self.votar(c, "titulos", **cambio)
            with self.assertRaisesRegex(ErrorEmpaque, esperado):
                votacion.abrir_votos(c, "titulos")
        pid = next(iter(leer_json(c / "clave_titulos.json")["piezas"]))
        for voto, esperado in (({"nota": 11}, "fuera de 0 a 10"), ({"clic": "quizá"}, "no entiendo")):
            self.votar(c, "titulos", votos={pid: voto})
            with self.assertRaisesRegex(ErrorEmpaque, esperado):
                votacion.abrir_votos(c, "titulos")


class Dibujo(Base):
    def fichas(self):
        return leer_json(EJEMPLO / "fichas.json")

    def test_cada_dibujo_y_cada_estilo(self):
        for nombre in motivos.CATALOGO:
            for estilo in "ABCD":
                svg, cajas = dibujo.componer({"texto": ["¿Y ESO?"], "elementos": [{"dibujo": nombre}]}, estilo)
                self.assertEqual(medir.revisar_svg(svg, cajas), ([], []), f"{nombre} en {estilo}")

    def test_papeles_sin_verde(self):
        for estilo, papeles in dibujo.estilos.PAPELES.items():
            for papel in papeles:
                svg, _ = dibujo.componer({"texto": ["HOLA"], "papel": papel, "elementos": [{"dibujo": "arbol"}]}, estilo)
                self.assertEqual(medir.verdes(svg), [], f"{estilo} {papel}")

    def test_las_medidas_atrapan(self):
        svg = '<svg><rect fill="#2fbf4a"/><image href="https://ejemplo.com/a.png"/><g id="texto"></g></svg>'
        caja = {"linea": "HOLA", "x": 1000, "y": 640, "ancho": 270, "alto": 70, "color": "#ffffff", "mayuscula": 40}
        e = " ".join(medir.revisar_svg(svg, [caja])[0])
        for esperado in ("no usa verde", "sin archivos ni enlaces", "se sale del margen", "duración del video", "no se lee a 168 px"):
            self.assertIn(esperado, e)
        self.assertEqual(medir.verdes('<a fill="#050d0a"/><a fill="#fdaa3e"/>'), [])

    def test_renglones(self):
        corte = letra.mejor_corte(["¿QUIÉN", "APAGÓ", "LA", "LUZ?"], 1010, 204)
        self.assertEqual(" ".join(corte), "¿QUIÉN APAGÓ LA LUZ?")
        self.assertGreater(letra.tamano(corte, 1010, 204), 95)
        with self.assertRaisesRegex(ErrorEmpaque, "no tiene «☃»"):
            dibujo.componer({"texto": ["☃"], "elementos": [{"dibujo": "ojo"}]}, "A")

    def test_no_se_dibuja_antes_de_elegir(self):
        c = self.carpeta()
        shutil.copyfile(EJEMPLO / "fichas.json", c / "fichas.json")
        with self.assertRaisesRegex(ErrorEmpaque, "después de que JC elija"):
            dibujo.dibujar(c)

    def test_el_texto_no_cambia(self):
        with self.assertRaisesRegex(ErrorEmpaque, "cambiaron el texto"):
            dibujo.dibujar_fichas(self.fichas(), "OTRA COSA", "t", self.d / "p")
        f = self.fichas()
        f["piezas"]["B"]["texto"] = ["OTRO"]
        with self.assertRaisesRegex(ErrorEmpaque, "B: el texto"):
            dibujo.dibujar_fichas(f, "YA SABÍAS", "t", self.d / "p")

    @CON_CONVERSOR
    def test_bocetos(self):
        pares = leer_json(EJEMPLO / "propuestas.json")["pares"]
        b = leer_json(EJEMPLO / "bocetos.json")
        with self.assertRaisesRegex(ErrorEmpaque, "faltan bocetos: a2"):
            dibujo.dibujar_bocetos(b, pares[:2], self.d / "b")
        with self.assertRaisesRegex(ErrorEmpaque, "el boceto cambió el texto"):
            dibujo.dibujar_bocetos(b, [{**pares[0], "texto": "OTRO"}], self.d / "b")
        b["piezas"]["a4"].update(estilo="A", papel="lila")
        r = dibujo.dibujar_bocetos(b, [pares[0], pares[3]], self.d / "b")
        self.assertIn("cuatro estilos", " ".join(r["errores"]))

    @CON_CONVERSOR
    def test_cinco_piezas_del_mismo_tamano(self):
        from PIL import Image
        r = dibujo.dibujar_fichas(self.fichas(), "YA SABÍAS", "t", self.d / "p")
        self.assertEqual(([e for p in r["piezas"] for e in p["errores"]], r["errores"]), ([], []))
        self.assertEqual([p["estilo"] for p in r["piezas"]], ["A", "B", "C", "D", "senal"])
        for p in r["piezas"]:
            for clave, medida in (("jpg", (1280, 720)), ("chica", (320, 180)), ("mini", (168, 94))):
                self.assertEqual(Image.open(self.d / "p" / p[clave]).size, medida)
            self.assertLess((self.d / "p" / p["jpg"]).stat().st_size, 2_000_000)

    @CON_CONVERSOR
    def test_misma_composicion_con_otro_color(self):
        a, b = (self.d / f"{n}.jpg" for n in "ab")
        r = dibujo.dibujar_fichas(self.fichas(), "YA SABÍAS", "t", self.d / "p")
        from PIL import Image, ImageOps
        im = Image.open(self.d / "p" / r["piezas"][0]["jpg"])
        im.save(a)
        ImageOps.invert(im).save(b)
        self.assertGreater(medir.parecido(a, b), dibujo.PARECIDO_MAX)


@CON_CONVERSOR
class Proceso(Base):
    def test_se_detiene_donde_toca(self):
        c = self.d / "ep"
        entrada.congelar(EJEMPLO / "guion.md", c, EJEMPLO / "ficha.json", episodio="ep")
        _, sigue = proceso.seguir(c)
        self.assertEqual((sigue["quien"], len(sigue["archivos"])), ("modelo", 2))
        self.assertIn("Prohibido: no se habla de apuestas", (c / "pedidos/base.md").read_text("utf-8"))
        self.assertNotIn("seis ángulos", (c / "pedidos/base.md").read_text("utf-8"), "la línea base no ve la skill nueva")
        for n in ("propuestas.json", "base.json"):
            shutil.copyfile(EJEMPLO / n, c / n)
        _, sigue = proceso.seguir(c)
        self.assertIn("una miniatura por opción", sigue["que"])
        pedido = (c / "pedidos/bocetos.md").read_text("utf-8")
        self.assertNotIn("sistema", pedido.split("# Pedido")[1])
        shutil.copyfile(EJEMPLO / "bocetos.json", c / "bocetos.json")
        self.assertEqual(proceso.seguir(c)[1]["quien"], "JC")
        clave = (c / "clave_titulos.json").read_bytes()
        self.assertEqual(proceso.seguir(c)[1]["quien"], "JC")
        self.assertEqual(clave, (c / "clave_titulos.json").read_bytes(), "repetir no cambia una votación ya armada")

    def test_ninguna_y_linea_base(self):
        c = self.carpeta()
        proceso.seguir(c)
        self.votar(c, "titulos", "ninguna")
        self.assertIn("no eligió ninguno", proceso.seguir(c)[1]["que"])
        self.votar(c, "titulos", "base")
        self.assertIn("línea base", " ".join(proceso.seguir(c)[0]))
        self.assertIs(proceso.criterios(c)["JC prefiere un par del sistema nuevo"], False)

    def test_entregar_solo_despues_de_votar(self):
        with self.assertRaisesRegex(ErrorEmpaque, "todavía no hay informe"):
            proceso.entregar(self.carpeta(), self.d / "fuera")

    def test_rubrica(self):
        c = self.carpeta()
        r = leer_json(EJEMPLO / "rubrica.json")
        escribir_json(c / "rubrica.json", r)
        self.assertEqual(proceso.puntuar(c)["piezas"]["m-a"]["total"], 85)
        for cambio, esperado in (({"revisor": "ejemplo"}, "no puede ser quien dibujó"),
                                 ({"piezas": {"m-a": {**r["piezas"]["m-a"], "claridad": 26}}}, "claridad"),
                                 ({"piezas": {"m-a": {**r["piezas"]["m-a"], "vetos": ["feo"]}}}, "veto que no conozco")):
            escribir_json(c / "rubrica.json", {**r, **cambio})
            with self.assertRaisesRegex(ErrorEmpaque, esperado):
                proceso.puntuar(c)

    @CON_CONVERSOR
    def test_demo_completa(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(empaque.main(["demo", str(self.d / "demo")]), 0)
            self.assertEqual(empaque.main(["entregar", str(self.d / "demo"), "-o", str(self.d / "salida")]), 0)
        informe = (self.d / "salida/informe.md").read_text("utf-8")
        self.assertIn("cumple los cuatro", informe)
        self.assertIn("sin aislar de la otra versión; costo sin medir", informe)
        for n, sha in leer_json(self.d / "salida/huellas.json").items():
            self.assertEqual(sha, huella((self.d / "salida" / n).read_bytes()))
        p = leer_json(self.d / "salida/packaging.json")
        campos = leer_json(ROOT / "discovery_labs/shared/methodology/contracts.json")
        self.assertEqual(set(p), set(campos["envelope"]))
        self.assertEqual(set(p["payload"]), set(campos["types"]["packaging"]["required"]))
        self.assertEqual(p["status"], "draft")

    @CON_CONVERSOR
    def test_si_cambian_las_fichas_se_vuelve_a_calificar(self):
        import os
        c = self.carpeta(hasta="fichas")
        self.assertEqual(proceso.seguir(c)[1]["quien"], "JC")
        futuro = (c / "clave_miniaturas.json").stat().st_mtime + 5
        os.utime(c / "fichas.json", (futuro, futuro))
        hechos, sigue = proceso.seguir(c)
        self.assertEqual(sigue["quien"], "lectores")
        self.assertTrue((c / "rubrica_anterior.json").is_file())

    @CON_CONVERSOR
    def test_con_un_modelo_solo_se_detiene_con_jc(self):
        """Un «modelo» de mentira que contesta mal la primera vez: el proceso le devuelve los errores y sigue."""
        falso = self.d / "modelo.py"
        falso.write_text(f'''
import json, sys
from pathlib import Path
ej, marca, p = Path({str(EJEMPLO)!r}), Path({str(self.d)!r}) / "ya", sys.stdin.read()
def ejemplo(n): return json.loads((ej / n).read_text("utf-8"))
if '"entendio"' in p: r = {{"entendio": [True, True, True, False]}}
elif "No conoces el canal" in p: r = {{"promete": "Que ya sabía", "leyo_texto": "YA SABÍAS", "duda": ""}}
elif "Revisas miniaturas" in p: r = ejemplo("rubrica.json")
elif "Dibuja una miniatura para cada opción" in p: r = ejemplo("bocetos.json")
elif "Título elegido" in p:
    assert "Consérvala como la pieza A" in p
    r = ejemplo("fichas.json")
elif "seis pares" in p:
    r = ejemplo("propuestas.json")
    if not marca.exists():
        marca.write_text("1"); [x.update(texto="UN TEXTO DEMASIADO LARGO AQUÍ") for x in r["pares"]]
else: r = ejemplo("base.json")
print("Claro, aquí va:\\n" + json.dumps(r, ensure_ascii=False))
''', "utf-8")
        c, comando = self.d / "ep", f"{sys.executable} {falso}"
        entrada.congelar(EJEMPLO / "guion.md", c, EJEMPLO / "ficha.json", episodio="ep")
        self.assertEqual(proceso.seguir(c, comando)[1]["quien"], "JC")
        self.assertIn("van de 1 a 4", (c / "pedidos/titulos_correccion1.md").read_text("utf-8"))
        self.votar(c, "titulos")
        self.assertEqual(proceso.seguir(c, comando)[1]["quien"], "JC")
        self.votar(c, "miniaturas")
        self.assertEqual(proceso.seguir(c, comando)[1]["quien"], "nadie")
        eventos = leer_json(c / "registro.json")
        self.assertEqual([e["paso"] for e in eventos], ["base", "titulos", "titulos_correccion1", "bocetos", "fichas", "lectura1", "lectura2", "lectura3", "lectura4", "juicio", "rubrica"])
        self.assertTrue(all(e["costo_usd"] is None for e in eventos), "un costo sin medir es null, no cero")

    def test_respaldo(self):
        c = self.carpeta()
        proceso.seguir(c)
        r = proceso.respaldar(c)
        self.assertNotIn("sistema", json.dumps(r))
        proceso.recuperar(r, EJEMPLO / "guion.md", self.d / "otro")
        self.votar(c, "titulos")
        shutil.copyfile(c / "votos_titulos.json", self.d / "otro/votos_titulos.json")
        self.assertEqual(votacion.abrir_votos(c, "titulos"), votacion.abrir_votos(self.d / "otro", "titulos"))
        with self.assertRaisesRegex(ErrorEmpaque, "no está vacía"):
            proceso.recuperar(r, EJEMPLO / "guion.md", self.d / "otro")
        with self.assertRaisesRegex(ErrorEmpaque, "no es el que se congeló"):
            proceso.recuperar(r, EJEMPLO / "ficha.json", self.d / "nuevo")

    def test_modelo_que_falla(self):
        c = self.d / "ep"
        entrada.congelar(EJEMPLO / "guion.md", c, EJEMPLO / "ficha.json")
        for comando, esperado in (("no-existe-este-comando", "no encuentro"), (f'{sys.executable} -c "print(1)"', "no devolvió JSON"),
                                  (f'{sys.executable} -c "raise SystemExit(3)"', "error 3")):
            with self.assertRaisesRegex(ErrorEmpaque, esperado):
                proceso.seguir(c, comando)


class Skills(unittest.TestCase):
    def test_lo_que_dicen_existe(self):
        for nombre in ("empaque", "miniaturas"):
            ruta = ROOT / f".claude/skills/{nombre}/SKILL.md"
            texto = ruta.read_text("utf-8")
            self.assertRegex(texto, rf"(?m)^name: {nombre}$")
            self.assertRegex(texto, r"(?m)^version: \d+\.\d+\.\d+$")
            for enlace in re.findall(r"\]\((\.\./[^)#]+)", texto):
                self.assertTrue((ruta.parent / enlace).exists(), enlace)
            for orden in re.findall(r"\$E (\w+)", texto):
                self.assertIn(orden, empaque.__doc__)

    def test_el_pedido_lleva_el_catalogo(self):
        c = dibujo.catalogo()
        self.assertEqual(c["dibujos"]["ojo"]["opciones"], {"mira": 0.0})
        self.assertTrue(all(d["que"] for d in c["dibujos"].values()))
        self.assertEqual(set(pedidos.ESTILOS), set(c["papeles"]))


if __name__ == "__main__":
    unittest.main()
