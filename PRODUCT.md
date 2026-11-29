# Product

## Register
brand

## Users
Constructoras, inmobiliarias y estudios de arquitectura/ingeniería en Chile que licitan, presupuestan o coordinan obras. Mercado secundario: Latinoamérica, con servicio remoto. Visitante típico: jefe de licitaciones, oficina técnica o gerente de proyectos con plazo corto que necesita cubicación o modelo BIM confiable.

## Product purpose
EBF Servicios (Edgard Bascuñán, Santiago) ofrece modelado BIM LOD 300–400 (arquitectura, estructura, MEP), coordinación BIM, cubicaciones, APU y presupuestos, apoyo en licitaciones, gestión de obra (ITO) y obras civiles/infraestructura (Civil 3D). Mensaje central: "Precisión BIM antes de construir" / "Lo que no se modela, se paga en obra". Éxito: reuniones agendadas y propuestas firmadas (formularios y agenda vía Make a Google Sheets y correo).

## Facts to preserve
- Cifras de portada confirmadas por Edgard: 15+ proyectos BIM, 10+ años de experiencia, 5+ clientes, LOD 400.
- Plazos de referencia: modelos 2–3 semanas, licitaciones 4–6 semanas, según complejidad.
- Trabajos pasados fueron para constructoras contratistas; no atribuir a mandantes públicos. No publicar datos personales, RUT ni dirección privada.
- Sitio bilingüe ES/EN; versión /latam.html con terminología por país.
- No inventar clientes, certificaciones, precios ni testimonios.

## Platform
web

## Stack
HTML/CSS/JS estático. Deploy: Cloudflare (worker/Pages paginaweb-ebf-2026) + GitHub edbascunan/paginaweb-ebf-2026; al subir a Cloudflare actualizar también GitHub.

## Accessibility
Piso de texto 11 px, contraste WhatsApp AA, skip link, foco visible y prefers-reduced-motion (aplicados 2026-11).

## Open decisions
- robots.txt: se permite a GPTBot y Google-Extended (decisión de Edgard 2026-11-29).