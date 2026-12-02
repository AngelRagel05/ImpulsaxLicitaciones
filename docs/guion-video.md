# Guion de vídeo · unos tres minutos

## Antes de grabar

Abre el proyecto local en el editor, con tres pestañas preparadas:

- `README.md`, en vista previa: principio y tabla resumen. Localiza también la ficha 7, Puerta de Hierro.
- `docs/metodologia.md`: deja localizadas la tabla de fuentes y la sección «Automatización: respuesta para el formulario».
- `data/review.json`: busca `601.2026.149`, cuyo motivo explica que la publicación del 24 es una formalización.

Comprueba que puedes abrir `data/pliegos/00301-2026_434/LegalDocumentReference.pdf` desde el enlace de la ficha 7. Déjalo preparado en la **página física 2**, con el importe al final. Usa la copia local; no necesitas buscar en portales ni esperar descargas. Mantén el explorador de archivos del editor visible para señalar `scripts/`.

Lee solo la columna «qué digo». La columna de pantalla es una indicación de grabación. El recorrido utiliza las tres pestañas del editor y un único PDF. Duración objetivo: **3:00**, a unas 130–140 palabras por minuto; haz las transiciones mientras hablas. Ensaya una vez con cronómetro para ajustar las pausas sin acelerar la demostración del PDF.

## Recorrido

| tiempo | qué digo | qué enseño en pantalla |
|---|---|---|
| 0:00–0:25 | El objetivo era buscar licitaciones publicadas inicialmente el veinticuatro de noviembre de dos mil veintiséis en España, relacionadas con desarrollo web, software o inteligencia artificial. El filtro económico es el presupuesto total del expediente sin IVA, inferior a setenta mil euros. Cuenta toda la duración inicial, no una anualidad ni el valor estimado con prórrogas. | README, principio: señalar criterios y tabla resumen. No abrir enlaces. |
| 0:25–0:56 | La búsqueda parte de datos oficiales de PLACSP: perfiles de contratación, plataformas agregadas y contratos menores. Se añadieron contrastes autonómicos y TED. Utilicé scripts Python para descargar y procesar los anuncios, y Codex como ayuda para programar, localizar documentos y estructurar la información. Aquí se conservan las fuentes y sus limitaciones. Se contrastaron fuentes adicionales, pero no se demostró exhaustividad nacional: el resultado son oportunidades confirmadas, no un censo completo. | Metodología: mostrar brevemente la tabla de fuentes y cobertura. Señalar la carpeta scripts en el explorador del editor; no recorrer código. |
| 0:56–1:25 | Antes de filtrar, el script consolida las versiones de cada expediente. Esto evita contar duplicados y confundir una actualización o una adjudicación con un anuncio inicial. Después combina códigos CPV y palabras relacionadas para generar candidatos. Ese filtro es amplio: no decide la inclusión. El agente contrasta el objeto y el importe con las fuentes, y deja los motivos de descarte en este registro. | Registro de decisiones, entrada 601.2026.149: mostrar el descarte porque el anuncio del día corresponde a formalización. Volver al README. |
| 1:25–2:03 | Para enseñar la evidencia uso solo un ejemplo: Puerta de Hierro. La ficha resume la creación de una base de datos en REDCap y la integración de datos anteriores. Desde aquí abro la copia del documento original guardada en el repositorio. En la página dos aparece el importe de tres mil setecientos euros sin IVA, que coincide con la ficha. Las referencias a páginas permiten comprobar cada dato. La extracción de texto ayuda a localizarlo; la fuente que lo respalda es este documento. | README, ficha 7: señalar Qué piden y Cuánto pagan. Pulsar el enlace al PDF local y mostrar la página física 2, al final: IMPORTE TOTAL (IVA NO INCLUIDO): 3.700,00 €. Volver al README. |
| 2:03–2:33 | El resultado son siete licitaciones confirmadas. Cada ficha incluye expediente, órgano, título, enlace y los cuatro bloques pedidos: qué piden, cuánto pagan, baremo y cierre. Los documentos originales están enlazados desde el repositorio. El agente contrastó importes, puntos, fórmulas y plazos; las contradicciones y los datos ausentes quedan escritos. También hay pruebas del filtrado y un registro de descartes. | En la misma ficha, recorrer los cuatro encabezados sin leer las tablas completas. Señalar la ausencia de fórmula publicada y el enlace al registro. Terminar en el resumen de siete. |
| 2:33–3:00 | Lo implementado son scripts y registros para esta prueba. Para ejecutarlo cada día propondría una tarea programada, ventanas solapadas y avisos de cambios. Añadiría conectores autonómicos con controles de paginación y cobertura. Para evolucionarlo a SaaS incorporaría organizaciones, permisos y un panel de revisión. Esa automatización diaria y el SaaS son propuestas: todavía no están desplegados. | Metodología, Automatización: mostrar Estado actual y el comienzo de Respuesta lista para copiar. No abrir otra aplicación. |

Texto hablado: **387 palabras**, contando solo la columna «qué digo». Los tiempos son orientativos; no incluyen la preparación anterior.
