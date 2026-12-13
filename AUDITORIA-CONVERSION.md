# Auditoría de conversión — ebf.cl (13-12-2026)

Objetivo: más reuniones agendadas y consultas calificadas de jefes de licitaciones, oficinas técnicas y gerentes de proyecto en Chile.
Base: lectura de index.html (rama mejoras-web-2026-12), formularios, CTAs y textos. No incluye datos de tráfico (GA4/Clarity), así que las prioridades son hipótesis hasta medirlas.

## Lo que ya funciona
- Promesa clara y diferenciadora: "Lo que no se modela, se paga en obra".
- Reducción de riesgo: primera reunión sin costo, NDA antes de recibir archivos, 3 revisiones por escrito, formatos abiertos (RVT, IFC, BCF), propuesta en 48 h.
- Captura en varios niveles: calculadora (rango de inversión), checklist de cubicación (lead magnet), agenda y formulario de contacto.
- WhatsApp flotante, que es el canal natural del B2B en Chile.
- Base técnica sana: HTML 200 en ~320 ms, imágenes webp, GA4 + Meta Pixel + Clarity, schema.org y FAQ.

## Hallazgos y mejoras (prioridad = impacto / esfuerzo)

### P1 — Alto impacto, bajo esfuerzo
1. **Medir antes de cambiar.** Verificar que se disparen eventos de conversión: envío de formulario, clic en WhatsApp, reunión agendada, descarga del checklist, uso de la calculadora. Revisar en Clarity dónde abandonan (grabaciones y mapas de calor de los últimos 30 días).
2. **Hero más concreto.** Hoy el titular es abstracto. Agregar una línea de resultado para el visitante, por ejemplo "Cubicación y modelo para tu licitación, con propuesta en 48 h", y un CTA específico en vez de solo "Agendar reunión".
3. **Un objetivo principal por pantalla.** Hay 5 caminos (agendar, calculadora, checklist, contacto, WhatsApp) y 15 secciones. Dejar 1 CTA primario (reunión o WhatsApp) y tratar el resto como secundarios.
4. **Barra de CTA fija en móvil** (Agendar / WhatsApp). El botón flotante actual está solo abajo a la derecha.
5. **Formularios duplicados.** "Agendar" y "Contacto" piden datos casi iguales. Unificar o diferenciarlos claramente. En contacto, agregar un campo de plazo o fecha de entrega para calificar urgencia.

### P2 — Alto impacto, esfuerzo medio
6. **Pruebas sociales con nombre.** Dos de tres testimonios dicen solo "Constructora contratista". Pedir autorización para citar nombre y cargo, y sumar logos o fotos. No inventar nada (regla de PRODUCT.md).
7. **Cifras de confianza más fuertes.** "5+ clientes" resta. Usar solo datos confirmados y medibles: 13 puentes modelados en LOD 400, m² modelados, UF presupuestadas, semanas ahorradas. Confirmar cada cifra con Edgard antes de publicar.
8. **Casos de éxito con resultado.** En Proyectos mostrar problema → solución → resultado (retrabajos evitados, semanas ahorradas), no solo el entregable.
9. **Ancla de precio.** La calculadora da un rango, lo que es bueno. Evaluar mostrar "desde X UF" por tipo de servicio. Decisión de Edgard; no publicar tarifas sin su aprobación.
10. **Seguimiento automático.** Revisar los correos que salen de Make/Resend tras cada formulario y sumar secuencia corta: confirmación inmediata, a las 24 h un recordatorio de agenda, a los 3 días un caso similar.

### P3 — Tráfico y SEO
11. **Idiomas en la misma URL.** Cada texto está duplicado ES/EN en el HTML. Considerar /en separada para evitar confusión de idioma en Google y reducir peso.
12. **Páginas de servicio y blog como entrada.** Optimizar cada servicio para búsquedas como "cubicación licitación Santiago" y enlazar desde los artículos al CTA de su tema.
13. **Presencia local:** Google Business Profile, LinkedIn de la empresa y de Edgard, reseñas.
14. **Campaña de prueba** en Google Ads con 2–3 búsquedas de alta intención una vez medida la conversión del sitio.

## Métricas objetivo (a definir con datos reales)
- Tasa visita → consulta (formulario + WhatsApp + agenda).
- Reuniones agendadas por semana.
- Calculadora: usuarios que la completan y los que piden cotización.
- Checklist: descargas y cuántas terminan en reunión.
- Velocidad móvil (LCP) y abandono por formulario.

## Orden de ejecución sugerido
Semana 1: P1.1 a P1.5 (medir + hero + CTA móvil + formularios).
Semana 2: P2.6, P2.7 y P2.8 (con datos y permisos de Edgard).
Semana 3 en adelante: P2.10, P3.11 a P3.14.
