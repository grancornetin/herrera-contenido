---
tipo: contenido
actualizado: 2026-11-11
fuentes: [07_MARCA_Y_MARKETING/03, CONTEXTO_CLAUDE_CODE §2 y §8]
---
# Anuncios (Meta Ads)

## Hechos y presupuesto
- Los clientes llegan **casi siempre por anuncios**. Antes el dueño prefería tráfico a la landing; **el 12-nov decidió probar mensajes directo a WhatsApp**.
- **Presupuesto: $50.000 CLP** [CONFIRMADO, 12-nov; antes $30.000]. Primer uso: **un anuncio de Pack Estrella** con destino **directo a WhatsApp** (prueba; la web aún no está actualizada).
- Antecedentes: un anuncio general de todos los servicios con ~$7.000 de gasto generó **1 conversación**; luego un anuncio de **Pack Estrella** con video de 13 s y clips reales de Fotocabina, 360 y Selfie Mirror, con objetivo de conversaciones por WhatsApp. Sin exportación de métricas validada: no atribuir causas.
- Landing: catálogo de packs `https://cotizador-grancornetin.vercel.app/packs/` (14 páginas de servicio). Verificar que sigue vigente antes de apuntar un anuncio.
- Si la cuenta publicitaria muestra campañas de otro negocio del dueño, **ignorarlas** en todo análisis de este proyecto (solo cuentan las de Herrera Producciones).

- **Precio en anuncios:** sí, como «desde $…» y «más traslado» [CONFIRMADO, 12-nov].

## Anuncio aprobado · Pack Estrella (12-nov) [CONFIRMADO]
- Video: `herrera-piezas/semana-02/anuncio-pack-estrella.mp4` (10,6 s, estilo limpio, sin texto).
- Para **cualquier evento** (no solo matrimonios) y con el precio **desde 1 hora** (decisión del dueño).
- Título: «Pack Estrella para tu evento».
- **Borrador creado en Meta vía Windsor (12-nov), todo en PAUSA hasta que el dueño active:** campaña «HP | Pack Estrella | WhatsApp | Nov 2026» (id 120248484295110146, objetivo Interacción) · conjunto «Maule mujeres 24-55 | Pack Estrella | 14 nov a 13 dic» (id 120248484297960146; presupuesto total $49.000 **repartido en 29 días**, del 14-nov al 13-dic, porque Meta pide mínimo ~$1.670 diarios y 30 días exigía $50.100; conversaciones en WhatsApp; Talca 40 km + Curicó 20 km + Linares 20 km; **mujeres** 24–55; sin intereses) · anuncio «Pack Estrella | Video limpio v2 | Desde 1 h» (id 120248485975740146; video 1725820612434100; botón WhatsApp).
- **Oferta final:** Pack Estrella desde $240.000 por 1 hora + traslado, y reservar la fecha con abono de $25.000 que se descuenta (dato real, sin descuentos inventados). Texto final: «Que la fiesta siga. Que el recuerdo quede. / Pack Estrella: Fotocabina con fotos impresas para llevarse, Plataforma 360 con videos para compartir y Selfie Mirror durante todo el evento. / Desde $240.000 por 1 hora, más traslado. Reservas tu fecha con un abono de $25.000 que se descuenta del total. / Escríbenos por WhatsApp, cuéntanos qué celebras y te ayudamos a elegir.» · Descripción: «Talca y Región del Maule».
- **Referencia:** la campaña «HP | Pack Estrella | WhatsApp | Oct 2026» gastó $29.866 y logró 11 conversaciones (~$2.700 c/u); la de todos los servicios, $7.876 y 1 conversación; la de tráfico a la landing, $4.234 y 170 clics sin conversaciones medidas (Windsor, últimos 3 meses).

## Cómo preparar un anuncio (sin publicar)
Copy, variantes, audiencia candidata, recursos reales y un resumen revisable. **No publicar, no subir gasto y no lanzar campañas nuevas sin autorización expresa.** No prometer «mensajes a montones» ni un anuncio ganador.
- **Público: mujeres** [CONFIRMADO, 12-nov: «mujeres nos contratan, hombres casi nada»]. Es segmentación del anuncio; los textos igual se escriben sin estereotipos de género. No mezclar intereses sin hipótesis; verificar la configuración actual antes de recomendar pasos de interfaz.
- Una sola variable cambia por prueba (oferta, gancho o creativo) y se registra la versión.
- Revisar que los recursos elegidos correspondan a la oferta (el editor puede sugerir «contenido relacionado» de otra campaña).
- Ubicaciones incompatibles con el destino: no habilitarlas a la fuerza.

## Qué medir
Rango de fechas, gasto, alcance, impresiones, frecuencia, CPM, reproducciones/retención, clics pertinentes, conversaciones iniciadas, **calificadas**, cotizaciones y **reservas**. Lectura del embudo (hipótesis, no diagnóstico): poca atención → gancho; atención sin clic → oferta/CTA; clic sin conversación → destino/fricción; conversaciones sin cotización → calidad/atención; cotizaciones sin reserva → disponibilidad/precio/confianza. No hay umbral de costo por mensaje aprobado.

## Ofertas candidatas
Pack Estrella (matrimonios), Dúo Fiesta, Punto Foto (rincón decorado), empresas/activaciones.

## Herramientas
Meta Ads Manager, WhatsApp Business (y catálogo), Metricool (gratis), Windsor.ai. Conocer la herramienta no significa tener acceso actual a sus datos.

Relacionado: [[audiencias-y-angulos]] · [[plantillas-de-piezas]] · [[reglas-de-oro]]

## Anuncio activo: G7 → landing del Pack Estrella (21-nov) [CONFIRMADO, activado por el dueño]
- **Decisión:** el destino pasa de WhatsApp directo a **landing** (octubre: WhatsApp directo 11 conversaciones y 0 agendamientos; landing de la Fotocabina 8 mensajes y 2 agendamientos con $31.052). Es una pista, no una prueba (muestras chicas).
- **Landing:** https://herrera-landing-pack-estrella.vercel.app (repo Cotizador, rama `landing-pack-estrella`). Detalle y eventos del pixel en `log.md` del 21-nov.
- **Campaña:** `120248606981650146` (Tráfico) · conjunto `120248606984110146` (mujeres 20–55 Maule, $3.000/día, visitas a la landing) · anuncio `120248606987660146` (G7 completo). Tope de gasto $50.000 (~16 días).
- **Texto aprobado:** título «Pack Estrella desde 1 hora»; texto «Tres experiencias para que tu evento se recuerde: Fotocabina, Plataforma 360 y Selfie Mirror, juntas en el Pack Estrella. Desde $240.000 por 1 hora, más traslado. Elige tus horas y cotiza tu fecha. Consultar no tiene costo.»; botón Más información; enlace con `?utm_source=meta`.
- **Receta de la campaña que funcionó (Fotocabina, oct):** Tráfico · mujeres 20–55 Maule · $3.000/día · optimización «visitas a la página de destino» · Advantage+ audiencia apagado · FB e IG feed/historias/reels · mejoras automáticas apagadas · botón Más información. Resultado: 1.421 clics, CTR 2,8 %, $22 por clic, 25.246 personas.
- **Cómo medir:** clics y costo por clic en Meta; en Administrador de eventos, `Contact` con `landing = landing-pack-estrella`; mensajes y agendamientos los cuenta el dueño. Meta no mide la conversación que nace dentro de la landing.
- **Variantes (siguiente):** versiones de G7 con otros clips y guion levemente distinto, mismo enfoque; una variable por prueba.

## Prueba de 5 enfoques para el anuncio Pack Estrella (12-nov) [en curso]
El dueño pidió que el anuncio lleve **texto en pantalla, música y voz en off** (no video mudo) y probar al menos 5 enfoques antes de elegir. Voz: **Pía** (ElevenLabs, voice_id 7lM6ne5oGCjAMr4g5EQc, modelo eleven_v4). Música: disco-funk estilo fines de los 70 generada en ElevenLabs (sin copiar canciones existentes). Clips: solo reales. Texto blanco Montserrat con sombra suave, **en la mitad inferior** (termina en y≈1380 de 1920, sobre la zona que tapa Instagram), sin cuadros [preferencia del dueño, 12-nov].
| # | Enfoque | Gancho (voz) | Texto inicial | Estado |
|---|---|---|---|---|
| 1 | Entretención | «¿Quieres que nadie se aburra en tu evento?» | Cero invitados aburridos | Hecho (15,9 s) |
| 2 | Precio y abono | «Tres experiencias para tu evento, desde 240 mil la hora» | 3 experiencias para tu evento | Hecho (15,9 s) |
| 3 | Recuerdo | «La fiesta se termina. Los recuerdos, no.» | — | Falta voz: ElevenLabs desactivó el plan gratis («actividad inusual») |
| 4 | Invitados protagonistas | «Así viven tus invitados el Pack Estrella» | Así lo viven tus invitados | Hecho (15,2 s) |
| 5 | Asesoría | «¿No sabes qué contratar para tu evento? Te ayudamos.» | ¿No sabes qué contratar? | Hecho (15,9 s) |
Predictor Higgsfield (0–100): E2 → total 43, gancho 28, viral 42, retención 95. Resto en proceso.
Plan: medir con el predictor de Higgsfield (máx. 16 s) y subir los 2–3 mejores como anuncios separados dentro del mismo conjunto en Meta, para que el gasto real decida.

### Correcciones del dueño (12-nov, ronda 2)
- Favoritos: **E1 (aburrimiento)** y **E4 (así viven tus invitados)**, pero el gancho falta pulirlo.
- **Voz:** en E4 Pía suena **argentina en las palabras con LL o Y** («llevan», «ayudamos», «Estrella»). Hay que corregir el acento antes de volver a generar. ElevenLabs desactivó el plan gratis («actividad inusual»): se necesita plan pagado.
- **Ganchos nuevos a probar:** A «Nunca organices un evento sin considerar esto» (pensar en los invitados y el recuerdo) · B «Si estás organizando un evento, esto es para ti» (servicios y cómo se viven, precio al final) · C «Así es como logras un evento inolvidable» (el Pack Estrella lleva la fiesta a otro nivel) · D **reseñas reales** de clientes como gancho visual y hablado (sin fechas; el dueño las envía).
- **Estilo de luz: lowkey** (guía de 24 esquemas de luz de Higgsfield, n.º 20: interior oscuro y con clima, una luz suave lateral, la sala en sombra pero legible, la cara siempre visible). Hecho como **corrección de color** sobre los clips reales (oscurecer, contraste, viñeta), sin regenerar con IA.

### Ronda 3 (12-nov)
- ElevenLabs pasó a **plan pagado**. Pruebas de acento de Pía con la frase «Pack Estrella… se llevan su foto. Ya sabes: te ayudamos»: (1) v4 con etiqueta [strong Chilean accent], (2) v4 con pronunciación fonética de LL/Y (/ʝ/), (3) modelo multilingual v2. El dueño elige.
- **Reseñas reales** (Google, 2023; usar sin fecha y con nombre + inicial del apellido): Karen M. «Excelente servicio, responsable con los horarios y muy amables en cuanto al trato con los invitados» · Liliana H. «Muy buen servicio, 100 % recomendables! Muy responsables y cordiales» · Juan Carlos F. «La experiencia es única y queda un lindo recuerdo para el momento mágico que uno quiere atesorar» · Fernanda P. «Excelente servicio, 100% recomendable… me encantó» · Aaron L. «Amables, puntuales, excelente atención» · Estefanía G. «Todo muy lindo, muy ordenado, los invitados quedaron muy contentos» · Pamela U. «Responsables, amables y preocupados, 100% recomendables» · Robert P. «Excelente servicio, 100% recomendable». Son sobre el servicio en general, **no sobre el Pack Estrella**: no presentarlas como reseñas del pack.
- Guion C aprobado. A y B rechazados por poco interesantes → reescritos con estructura de historia.
- Luz: el lowkey por corrección de color fue rechazado («se pierden detalles, parece un degradé»). El dueño quiere luz **pareja, cinematográfica y cuidada** en todo el video. La corrección de color no crea luz; la opción real es reiluminar con IA (Seedance 2.5, 35 créditos Higgsfield por tramo de 5 s). Pendiente prueba en el gancho.

### Tanda 2 (12-nov) · 6 enfoques con Pía en acento chileno
Voz: eleven_v4 con etiqueta `[strong Chilean accent]` (prueba 1, elegida por el dueño). Textos del dueño pulidos:
- **A · Decoración:** «Nunca organices un evento sin pensar en esto: al otro día, nadie habla de la decoración. Todos recuerdan lo que vivieron. Por eso te brindamos tres experiencias para hacerlo inolvidable…» (20,8 s)
- **B · Organizando:** «Si estás organizando un evento, esto es para ti. Tus invitados lo van a recordar por lo que vivan en él… Cada una crea un recuerdo diferente…» (23 s)
- **C · Inolvidable:** aprobado (17,9 s)
- **D · Reseñas:** «[susurro] Esto es lo que andan diciendo de nosotros…» + 3 tarjetas de reseña reales (Juan Carlos F., Estefanía G., Karen M.), sin fechas ni estrellas (las capturas no traen puntuación) (20,4 s)
- **Aburrimiento** (15,9 s) e **Invitados** (14,6 s), rehechos con el acento corregido.
Música: la misma pista disco-funk. Pendiente: medir con el predictor (máx. 16 s: se miden los primeros 16 s) y decidir la prueba de luz con IA.
