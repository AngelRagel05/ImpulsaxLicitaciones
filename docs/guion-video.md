# Guion de vídeo · borrador de unos tres minutos

Grabar después de cerrar la revisión. No afirmar exhaustividad mientras existan fuentes o candidatos pendientes. Mostrar el README, el registro de candidatos, una página del pliego y el código, sin recorrer cada expediente.

## 0:00–0:25 · Objetivo y reglas

«Para este reto he buscado anuncios iniciales de licitación publicados el 24 de noviembre de 2026. He aplicado el límite al presupuesto base sin IVA de toda la duración inicial y he dejado ese criterio visible en la entrega. También he diferenciado desarrollo e integración de la compra exclusiva de licencias.»

## 0:25–1:05 · Obtención y filtro

«He utilizado los datos abiertos oficiales de PLACSP, plataformas agregadas y contratos menores. He contrastado TED y los principales portales autonómicos, conservando originales y huellas. El script reúne versiones antes de filtrar: una actualización o adjudicación del día 24 no es una licitación nueva. Después combina CPV y términos amplios. Reviso los trabajos y registro los motivos de descarte.»

## 1:05–1:55 · Pliegos y evidencia

«Accedo al PCAP, PPT y anexos desde las referencias oficiales. En Puerta de Hierro, el ATOM no enlazaba los pliegos: abrí el tablón con el navegador y recuperé sus enlaces desde el XML original. Extraigo texto por páginas y uso la IA para estructurar los cuatro bloques. Después contrasto cifras, fórmulas y cierre con el documento. En Burgos detecté incoherencias en las variables de la fórmula y en el importe con IVA: las señalo sin corregir la fuente.»

## 1:55–2:30 · Entrega y comprobación

«El README contiene el resultado para que se pueda leer directamente. Desde cada ficha se puede ir a las evidencias y desde la metodología al proceso reproducible. El registro conserva también candidatos descartados y casos fronterizos. La selección queda en siete y las limitaciones de cobertura están señaladas expresamente. Ávila se descarta porque el presupuesto total supera el límite; sus lotes y fecha inicial no están verificados, sin que eso cambie el descarte. He añadido pruebas de las reglas que más fácilmente producen errores: umbral estricto, importes ausentes y fecha de anuncio frente a actualización.»

## 2:30–3:05 · Automatización

«Para dejarlo funcionando diariamente programaría la ingestión con una ventana solapada, conectores por plataforma y detección de cambios. Guardaría documentos y versiones, y enviaría avisos sobre nuevas oportunidades o cambios de plazo. La IA extraería cada campo con su evidencia y los datos críticos pasarían por revisión. Para evolucionarlo a SaaS añadiría organizaciones, perfiles de encaje, permisos y un panel de revisión, manteniendo el mismo proceso de captura y trazabilidad.»

Herramientas utilizadas: Codex, búsqueda web, Python, XML/ATOM, pypdf y renderizado de las páginas originales de los PDF. El guion debe ajustarse a las comprobaciones finalmente completadas.
