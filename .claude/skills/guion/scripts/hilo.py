"""Integridad del plan privado, sin puntuar interés ni inferir causalidad."""

import hashlib
import json
import re


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def texto(x):
    return isinstance(x, str) and bool(x.strip())


def campos(obj, nombres, lugar):
    exigir(isinstance(obj, dict), f"{lugar}: se esperaba un objeto")
    for k in nombres.split():
        exigir(texto(obj.get(k)), f"{lugar}: falta {k}")
    return obj


def lista(obj, k):
    exigir(isinstance(obj.get(k), list), f"falta lista {k}")
    return obj[k]


def puente(t):
    nexo = t["conector"].replace("_", " ")
    return f"{t['resultado'].rstrip('.')} {nexo} {t['accion'].rstrip('.')}."


def revisar(plan, escenas, claims, pregunta, *, escrito=False):
    try:
        comprobar(plan, escenas, claims, pregunta, escrito)
    except ValueError as exc:
        return [str(exc)]
    return []


def comprobar(plan, escenas, claims, pregunta, escrito):
    def evidencia(obj, lugar, editorial=False):
        ids = lista(obj, "evidencia")
        exigir((ids or editorial) and all(texto(i) and i in claims for i in ids),
               f"{lugar}: falta evidencia o referencia desconocida")

    campos(plan, "principal", "hilo")
    h = campos(plan.get("hook"), "mecanismo primera contexto conflicto brecha pregunta promesa reserva pago", "hook")
    c = campos(plan.get("cierre"), "primera ultima imagen_inicial imagen_final conexion antes despues respuesta", "cierre")
    exigir(h["primera"] == c["primera"] != c["ultima"] and c["antes"] != c["despues"],
           "revisa el par de frases y el cambio de significado")
    exigir(h["pregunta"] == pregunta, "el hook difiere de la pregunta central")
    evidencia(h, "hook")
    exigir(c["respuesta"] == h["pago"], "la respuesta central no corresponde al pago")
    ids = [e["id"] for e in escenas if e["intencion"] != "seccion"]
    exigir(ids and all(texto(x) for x in ids) and len(set(ids)) == len(ids), "faltan escenas o hay IDs repetidos")
    pasos = []
    for u in lista(plan, "unidades"):
        campos(u, "escena tipo", "unidad")
        if u["tipo"] == "paso":
            pasos.append(u["escena"])
        else:
            exigir(u["tipo"] in ("montaje", "descripcion", "demostracion", "lista", "extra"), "tipo desconocido")
            campos(u, "funcion", u["escena"])
    exigir([u["escena"] for u in plan["unidades"]] == ids and pasos and pasos[0] == ids[0],
           "cobertura u orden de escenas incorrecto")
    fin = ids.index(pasos[-1])
    for i, u in enumerate(plan["unidades"]):
        exigir((u["tipo"] == "extra") == (i > fin), "extras solo después del cierre")
    if escrito:
        por_id = {e["id"]: e for e in escenas}
        final = por_id[pasos[-1]]
        voz = final["texto"].strip().removesuffix(final["meta"].get("cta", "").strip()).rstrip()
        exigir(por_id[pasos[0]]["texto"].strip().startswith(c["primera"]) and voz.endswith(c["ultima"]),
               "los extremos narrativos no coinciden con la locución sin CTA")

    aristas = []
    for t in lista(plan, "transiciones"):
        campos(t, "de a resultado conector literal pendiente accion necesidad cambio_escena intercambio", "transición")
        lugar = f"{t['de']} → {t['a']}"
        aristas.append((t["de"], t["a"]))
        exigir(not re.search(r"\by\s+entonces\b", t["literal"], re.I),
               f"{lugar}: Y ENTONCES, identifica qué obliga a avanzar")
        exigir(t["conector"] in ("PERO", "POR_LO_TANTO") and t["literal"] == puente(t),
               f"{lugar}: falta la oración literal con PERO o POR LO TANTO")
        exigir(type(t.get("solo_editorial")) is bool, f"{lugar}: declara solo_editorial como booleano")
        evidencia(t, lugar, t["solo_editorial"])
    exigir(aristas == list(zip(pasos, pasos[1:])), "cobertura de transiciones distinta de los pasos consecutivos")

    pos = {x: i for i, x in enumerate(ids[:fin + 1])}
    registro = {}
    for q in lista(plan, "preguntas"):
        campos(q, "id abre pregunta falta resuelve respuesta emocion estado", "pregunta")
        k = q["id"]
        exigir(k not in registro, f"pregunta duplicada {k}")
        registro[k] = q
        ini, limite = pos.get(q["abre"]), pos.get(q["resuelve"])
        exigir(ini is not None and limite is not None and ini <= limite, f"{k}: apertura o resolución fuera de orden")
        evidencia(q, k)
        if q["estado"] == "abierta":
            campos(q, "justificacion", k)
            exigir(q["resuelve"] == pasos[-1], f"{k}: explica el límite en el desenlace")
        else:
            exigir(q["estado"] == "resuelta" and "justificacion" not in q, f"{k}: estado incompatible")
        for r in lista(q, "parciales"):
            campos(r, "escena respuesta", k)
            exigir(ini <= pos.get(r["escena"], -1) <= limite, f"{k}: parcial fuera de intervalo")
            ini = pos[r["escena"]]
    principal = registro.get(plan["principal"])
    exigir(principal and (principal["abre"], principal["pregunta"], principal["respuesta"]) ==
           (pasos[0], h["pregunta"], h["pago"]), "la promesa principal no tiene pago correspondiente")
    for e in escenas:
        if e.get("tabla") or e.get("meta", {}).get("grafico"):
            unidad = plan["unidades"][ids.index(e["id"])] if e["id"] in ids else {}
            q = registro.get(campos(unidad, "grafica", e["id"])["grafica"])
            exigir(q and pos.get(e["id"], -1) >= pos[q["abre"]], f"{e['id']}: gráfica sin pregunta previa")
        for marca, campo in (("abre", "abre"), ("paga", "resuelve")):
            valores = e.get("meta", {}).get(marca, [])
            for k in valores if isinstance(valores, list) else [valores]:
                exigir(texto(k), f"{marca}: identificador inválido")
                q = registro.get(k)
                exigir(q and q[campo] == e["id"], f"{e['id']}: {marca} no corresponde a {k}")



def lectura(ronda):
    """Solo la vista para JC. El orden y la clave se conservan en el expediente técnico."""
    campos(ronda, "tema duracion voz", "ronda")
    opciones = lista(ronda, "opciones")
    exigir(len(opciones) == 5, "se necesitan cinco opciones")
    for op in opciones:
        campos(op, "id mecanismo texto", "opción")
    for k in ("id", "mecanismo", "texto"):
        exigir(len({o[k].strip().casefold() for o in opciones}) == 5, f"opciones repetidas en {k}")
    return "\n\n".join(f"{i}. {o['texto']}" for i, o in enumerate(opciones, 1)) + "\n"


def huella(ronda):
    return hashlib.sha256(json.dumps(ronda, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def votos(ronda, notas):
    """Mismo contrato de decisiones_editoriales de capítulos, un recibo por ronda."""
    lectura(ronda)
    sello = huella(ronda)
    campos(notas, "ronda_sha256 fuente", "votos")
    exigir(notas["ronda_sha256"] == sello, "cambió la ronda o su orden")
    filas = lista(notas, "votos")
    exigir(len(filas) == 5, "faltan valoraciones")
    decisiones = []
    for n, (op, v) in enumerate(zip(ronda["opciones"], filas), 1):
        exigir(isinstance(v, dict) and v.get("numero") == n, "orden de votos incorrecto")
        valor = v.get("valor")
        exigir(type(valor) in (int, float) and 1 <= valor <= 5, "nota fuera de 1 a 5")
        exigir(isinstance(v.get("motivo", ""), str), "motivo debe ser literal")
        decisiones.append(dict(id=f"hook-{sello[:12]}-{n}", tipo="voto", objeto=op["id"],
                               valor=valor, motivo=v.get("motivo"), fuente=notas["fuente"]))
    return {"ronda_sha256": sello, "decisiones_editoriales": decisiones}
