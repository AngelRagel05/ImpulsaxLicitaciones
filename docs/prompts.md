# Prompts utilizados

Este archivo contiene extractos literales de instrucciones realmente utilizadas en esta conversación. No es una exportación completa ni reproduce instrucciones internas del asistente. Para entregar la conversación completa se debe exportar el chat desde la aplicación.

## Encargo original

> Saca todas las licitaciones publicadas el 24 de noviembre de 2026 en España relacionadas con desarrollo web, software e inteligencia artificial, con un importe inferior a 70.000 €.

> Para cada licitación queremos sus datos básicos (número de expediente, órgano de contratación, título y enlace directo) y estos 4 bloques sacados directamente de los pliegos (PCAP/PPT):
>
> - **Qué piden:** objeto y trabajos, en 3-4 líneas.
> - **Cuánto pagan:** importe sin y con IVA, duración, prórrogas y forma de pago.
> - **Baremo:** tabla con `criterio | puntos | cómo se calcula` (incluye la fórmula del precio y el criterio de anormalidad/baja temeraria).
> - **Cierre:** fecha y hora exacta, y dónde se presenta.

## Decisiones de alcance

> yo lo veo claro, solo lo que se ha publicado el dia 24 de noviembre

> veo bien coger el importe sin IVA, pero hay que dejarlo puesto

> se valida manualmente

> lo quiero hacer bien me da igual el tiempo, quiero demostrar que se hacerlo

## Organización de la entrega

> yo lo haria por capas, en el README el trabajo final sin sobreexplicar cosas pero poner enlaces a otro .md por si alguien tiene dudas o si quieren ver de donde saco la informacion, etc etc

## Fragmentos del plan autorizado para implementar

> Encontrar todas las licitaciones de entidades públicas españolas cuyo anuncio inicial se publicó el **24/11/2026**, relacionadas con desarrollo web, software o IA y con **presupuesto base sin IVA inferior a 70.000 €**. El tiempo de preparación no estará limitado.

> Se incluyen desarrollo, adaptación, integración y mantenimiento evolutivo. Se excluyen suministros exclusivos de licencias, equipos, formación y soporte sin esos trabajos. Los casos fronterizos se documentarán.

> La IA ayudará a localizar y estructurar información. Se validarán manualmente todas las fichas y los descartes fronterizos. Los datos ausentes o documentos inaccesibles se señalarán expresamente, sin inferir su contenido.

> No se publicará ni enviará la candidatura durante la preparación; la publicación se realizará tras la revisión del usuario.

## Continuación de la revisión

> descargo ese PDF, sigue comprobando la cobertura y las rectificaciones para dejar cerrado todo lo demás.

> seguimos por donde lo dejamos

> vamos a intentar contrastar las comunidades donde seguimos dependiendo solo de PLACSP, para cerrar esas limitaciones y comprobar que no falta ninguna licitación

> Continúa intentando cerrar las limitaciones de cobertura de las 12 comunidades y ciudades pendientes. Revisa primero las consultas ya realizadas para no repetirlas y busca vías oficiales alternativas: datos abiertos, APIs, tablones, boletines y perfiles de los órganos de contratación.
>
> Prioriza las fuentes que permitan recuperar anuncios iniciales del 24/11/2026, incluidos procedimientos ya cerrados. No consideres una fuente independiente si simplemente reproduce el mismo conjunto de PLACSP.
>
> Contrasta los nuevos resultados con el registro existente y revisa los pliegos de cualquier candidato que pueda cumplir los criterios. Actualiza la tabla de metodología con la fuente, consulta, resultado, evidencia y limitación restante de cada territorio.
>
> Si no puedes cerrar alguna limitación, explica exactamente qué comprobación falta y qué impide realizarla. No afirmes exhaustividad sin evidencia ni construyas una aplicación nueva para esta revisión.

## Contraste mediante navegador

> Intenta acceder mediante el navegador a GLIC, los portales de Asturias y BOCYL. Si consigues entrar, consulta los anuncios del 24/11/2026, incluyendo procedimientos cerrados, y contrástalos con nuestro registro.
>
> Si siguen fallando, déjame una lista de comprobaciones manuales con el enlace exacto, los filtros que debo aplicar, qué documentos o resultados guardar y cómo identificar posibles candidatos.
>
> Distingue los bloqueos técnicos de las limitaciones de cobertura: acceder a un boletín no garantiza que contenga todas las convocatorias. En Castilla y León, comprueba también qué cobertura falta más allá del BOP de Ávila.
>
> Actualiza la tabla existente con lo que realmente se haya comprobado y mantén abiertas únicamente las limitaciones que sigan sin resolverse.

> retomemos por donde lo dejamos

## Seguimiento de referencias y BOP pendientes

> Continúa desde el estado actual del repositorio y del registro de verificación, sin repetir las comprobaciones terminadas.
> 1. En GLIC, revisa las referencias pendientes que no se localizaron en los ZIP. Comprueba en sus fichas oficiales la fecha del anuncio inicial, el presupuesto sin IVA y el alcance de los trabajos. No descartes una referencia solo porque no aparezca en los ZIP.
> 2. Revisa los ocho BOP pendientes de Castilla y León correspondientes al 24/11/2026. Contrasta cualquier candidato con el registro existente y consulta sus pliegos cuando sea necesario.
> 3. Actualiza la tabla de metodología y el registro con los resultados y sus evidencias. Mantén como pendientes los casos que no puedas verificar, indicando exactamente qué dato falta.
> Al terminar, indica si cambia la selección de siete licitaciones y enumera únicamente las limitaciones que sigan abiertas. No confundas terminar estas comprobaciones con demostrar exhaustividad nacional.

## Cierre de la comprobación INAEM

> Termina esa última comprobación de INAEM y deja actualizado el registro. Cuando acabes, dime si seguimos con las siete licitaciones y qué queda pendiente exactamente.


## Revisión final: extractos literales del encargo

> Vamos a cerrar la revisión y preparar la entrega final. Lee el estado actual del repositorio y el registro de verificación para continuar sin repetir comprobaciones terminadas.
>
> Comprueba la fecha del anuncio inicial, el objeto y el presupuesto sin IVA de cada lote. Revisa los pliegos de los lotes que puedan encajar con los criterios del proyecto.
>
> Conserva expresamente cualquier contradicción o dato no especificado; no lo completes por intuición. Si detectas cambios posteriores, distínguelos de las condiciones originales.
>
> No amplíes la búsqueda general a nuevos portales salvo que sea necesario para resolver una incidencia concreta de esta revisión. No publiques, hagas commits ni envíes la candidatura.

## Decisión de cierre de Ávila: extractos literales

> No continúes buscando sus lotes. Conserva la precisión «lotes y fecha inicial no verificados», pero deja claro que esos datos no cambian su exclusión por importe ni bloquean la entrega
>
> Actualiza los archivos existentes para que README, metodología y registro reflejen esta decisión y no presenten Ávila como una comprobación necesaria pendiente. Mantén las siete licitaciones seleccionadas y las limitaciones reales de cobertura, sin afirmar exhaustividad nacional
