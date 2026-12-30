---
name: continuidad-visual
description: Prepara o revisa fichas de personaje, estilo y escenarios, paleta por plano y continuidad entre generaciones para storyboards, animación y video con referencias. Activar al cambiar de clip, modelo o versión visual.
---

# Continuidad visual entre generaciones

## Preparación

1. Identifica el corte vigente, el orden narrativo y las imágenes elegidas por el usuario. Si el corte tiene varias paletas, asigna una referencia por etapa. Preserva las excepciones narrativas y registra cuál fue el criterio si falta una decisión.
2. Define rasgos estables, cambios de luz, orientación, escala y objetos. Separa color local y luz incidente. Toma los colores de referencia de la imagen real y describe su función. Conserva la versión previa.
3. Prepara una imagen por categoría por defecto, máximo dos por categoría. Usa una segunda solo si resuelve una ambigüedad concreta. Evita texto dentro del arte.
   - Personaje. Frente, perfil y espalda alineados, detalle facial y accesorio crítico. Bloquea silueta, edad, proporciones, prendas y lateralidad.
   - Estilo. Repite el mismo encuadre en las fases de color. Fija tratamiento de línea, sombra, luz y efectos prohibidos.
   - Escenarios. Fondos sin actores, con hitos espaciales, entrada, salida y dirección de luz. Distingue mundos aunque compartan atmósfera.
4. Entrega un mapa de planos con identificador, ancla, paleta, transición y continuidad de entrada y salida. Conserva los nombres, orden y originales. Si una edición generativa cambia anatomía, geometría o acción, márcala como alternativa y no sustituyas el original sin revisión.

## Uso por clip

Adjunta el encuadre local y las fichas pertinentes en orden explícito. Identifica la vista o cuadrante que aplica. Si hay límite de referencias, prioriza el encuadre y el rasgo que puede cambiar en esa toma. No uses una cuadrícula como fotograma inicial. Evita que el modelo copie paneles, marcos o múltiples personajes. Para planos consecutivos conserva el último fotograma aprobado como referencia si el corte lo permite.

Plantilla de prompt
> Use [shot] for framing and motion. Use [character] for identity only, [style phase] for linework and light, [set] for geography. Render a single uninterrupted image. Preserve [invariants]. Only [allowed change] may vary. End on [next anchor]. No reference grid or labels.

## Revisión y entrega

Compara el final y el principio de clips contiguos. Verifica rostro, vestuario, escala, eje, apoyo, luz, paleta y ausencia de duplicados. Las estelas y dibujos de impacto deben volver a anatomía estable. Comprueba el primer plano de color y el cierre. Si falla una toma, corrige solo esa toma. Nunca lances renders con coste sin autorización.

Versiona fichas, mapa, guía, fuentes y cambios en una carpeta por proyecto, secuencia y versión. Registra modelo, parámetros conocidos, resultados y limitaciones. Mantén privados los activos del usuario. Si no hay almacenamiento conectado, entrega un paquete local. No declares probada la continuidad en video con solo revisar imágenes.

## Prueba mínima sin servicios externos

Entrada ficticia: 001 bosque gris, 002 relámpago ámbar, 003 refugio rojo. Salida esperada: tres fichas, tabla 001–003, gris neutro en 001, color limitado al rayo en 002, paleta cálida en 003. Una prenda azul en 001 o un segundo protagonista en 003 impiden aprobar. Si el reflejo del rayo se adelanta, corrige 001 y conserva las demás tomas.
