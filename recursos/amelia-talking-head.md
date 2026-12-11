---
tipo: recursos
actualizado: 2026-12-11
fuentes: [mensaje del dueño en el chat, 11-dic-2026; colección de prompts «Talking Head Prompt Collection» (PDF de 51 páginas enviado por el dueño, autor @promptcraft.lab)]
---
# Amelia como «talking head» (presentadora a cámara)

## Reglas del dueño [CONFIRMADO, 11-dic]
- Si una pieza necesita una presentadora a cámara o una voz, **se puede usar a Amelia en Higgsfield**.
- **Peinado siempre igual:** pelo liso perfecto, partidura al medio, con algunos mechones que enmarquen el rostro.
- **Flujo:** generar la imagen base con **Higgsfield Soul v2** → después **cambiar la camiseta por la del staff** (ya está subida a Higgsfield como referencia) y corregir ropa y detalles con **Nano Banana**.
- **Escenarios:** se van cambiando de una pieza a otra; las instrucciones de la colección sirven de base.
- **Voz hablada:** la regla de «reels sin voz» (regla 4 de [[reglas-de-oro]]) **se puede cambiar si la pieza lo necesita** (el dueño no recuerda cuándo se fijó). Se decide pieza por pieza.
- Sigue valiendo lo de [[creadora-digital]]: Amelia presenta y explica (habla como Herrera, «nosotros»), nunca es clienta, invitada ni testimonio; etiqueta de IA de Instagram; no escribir «Amelia» en la instrucción; voz de Pía.

## Cómo está armada cada instrucción de la colección
Todas siguen el mismo esqueleto, en inglés, que es lo que mejor entienden los modelos:
1. **Plano:** «Create a medium shot with a person from the uploaded reference.»
2. **Sujeto:** de la mitad del torso hacia arriba, centrada, mirando a cámara; **conservar la identidad exacta** de la referencia (estructura ósea, ojos, nariz, labios, tono de piel, proporciones; sin cambios de edad ni rasgos); textura fotográfica real con poros.
3. **Expresión:** boca entreabierta «a mitad de frase», mirada a cámara, gesto natural sin exagerar.
4. **Ropa:** en la colección, polera negra oversize; **en Herrera se reemplaza después por la polera del staff**.
5. **Acción:** sentada o de pie, manos en gesto de explicar.
6. **Entorno:** un lugar concreto con 3–4 objetos reconocibles y fondo desenfocado.
7. **Luz:** suave de frente, sombras naturales, a veces un borde de luz cálida o un fondo de color.
8. **Estilo:** fotorrealista, como foto de celular o cuadro de video; lente 50 mm o estándar; profundidad de campo corta.
9. **Detalles:** piel real (micro textura, vello fino, nada plástico), tela con pliegues por gravedad, fondo que acompaña sin robar atención.

## Instrucción base para Amelia (adaptada)
Cambiar solo el bloque **Environment** según la pieza.
```
Create a medium shot with a person from the uploaded reference.

Subject: The subject from the uploaded reference, seen from mid-torso up, centered, facing the camera with a slight forward head tilt. Preserve exact facial identity from the reference: bone structure, face shape, eyes, nose, lips, skin tone, proportions. No age, ethnicity, or feature changes. Photorealistic texture, natural pores, realistic skin shading. Hair: perfectly straight and smooth, center part, with a few loose strands framing the face.

Expression: Mouth slightly open in a natural mid-speech position, upper teeth faintly visible, eyes looking straight into the camera, warm and engaged, conversational, without exaggeration.

Outfit: Plain black crew-neck T-shirt tucked into jeans.

Action: Standing, shoulders relaxed, one hand raised in a natural explanatory gesture as if talking to a friend about an event.

Environment: [ESCENARIO]

Lighting: Soft, diffused key light from the front-left, gentle natural shadows, subtle warm rim light separating the subject from the background.

Art Style: Photorealistic smartphone video frame look, eye level, standard lens, shallow depth of field: face and hands sharp, background softly blurred. True-to-life colors, no filters, no beauty retouching.

Details: Realistic skin with micro-texture, natural pores and soft peach fuzz, no plastic or over-smoothed look. T-shirt fabric with natural gravity-driven folds. Background elements present but secondary.
```
Después: Nano Banana para poner la **polera del staff** (referencia en Higgsfield) y limpiar detalles. Formato de trabajo: 3:4 (en 9:16 el modelo tiende a dibujar interfaz de historias; ver [[creadora-digital]]).

## Escenarios para ir rotando (propuestos para Herrera)
Basados en los de la colección, llevados a contexto de eventos. El dueño elige.
- **Jardín de centro de eventos al atardecer:** pasto, guirnaldas de luces cálidas desenfocadas, sillas Tiffany al fondo.
- **Salón de eventos antes de la fiesta:** mesas montadas con manteles blancos, centros de mesa, luces cálidas en bokeh.
- **Terraza de madera con baranda y árboles detrás** (de la colección: deck con vegetación).
- **Rincón decorado** (sin decir que lo ponemos nosotros): pared con molduras y un cuadro que enmarca la cabeza, lámpara a un lado (de la colección).
- **Pasillo de recinto con luces de colores** en magenta y morado de fondo, como las luces de la pista (de la colección: fondo con luz magenta).
- **Interior luminoso tipo living** con plantas y una lámpara reflejada en un espejo (de la colección).
Evitar lo que ya se descartó: lobby de hotel, estudio perfecto, piel plástica.

## Sobre el PDF de la colección
Son 51 páginas de una colección de terceros (@promptcraft.lab). Mientras `herrera-contenido` siga **público**, aquí queda el esqueleto y la versión adaptada, no la copia completa. Cuando el repo pase a privado se puede guardar el PDF en `recursos/`.

Relacionado: [[creadora-digital]] · [[reglas-de-oro]] · [[produccion-de-anuncios]]
