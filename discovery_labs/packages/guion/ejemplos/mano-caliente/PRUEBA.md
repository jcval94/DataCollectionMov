# Prueba 1 · Modelo sencillo contra referencia

25 de diciembre de 2026. JC la autorizó en el chat. **Voto pendiente.** Quien vaya a votar no debe abrir `referencia/`.

| | |
|---|---|
| Quién escribe | Claude Haiku, en un agente aparte, solo con las fichas. Sin internet, sin ver la referencia ni el plan |
| Contra qué | La referencia, escrita por Claude Opus 5.6, que también hizo el plan |
| Ciclo | 12 fichas y 3 correcciones en total. Ninguna escena llegó al tope de intentos |
| Orden | Sorteado como A y B |
| Pasa si | La versión del modelo sencillo queda a medio punto o menos |

**Clave sellada.** SHA-256 `a5cbfffb639b58faffb4a1d71aa03ef981a93a17ab0587f45e72196ce7081f42`. Se publica junto con los dos textos después del voto.

**Lo que corrigió la prueba en la herramienta**

- La primera ficha pedía decir la pregunta del video y prohibía una de sus palabras. `validar` ya lo detecta.
- El guion completo se revisaba solo al final. Ahora la corrección del cierre le llega a quien escribe. Se aplicó durante esta prueba, así que el modelo la recibió después de terminar su primera vuelta.
- Decía cuántas palabras sobraban de más, y contaba los rótulos como escenas por escribir.

**Límites.** Un tema, una corrida y un solo votante. Quien escribió la referencia también hizo las fichas, lo que le da ventaja.
