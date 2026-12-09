# SONOAMBIENTAL v2.0

Aplicación web estática para organizar campañas de monitoreo de ruido ambiental, registrar estaciones y mediciones, procesar estadística descriptiva e inferencial, contrastar LAeqT con los valores ECA para Ruido, visualizar puntos UTM WGS84 y generar informes imprimibles.

## Tecnologías

- **HTML5:** estructura de módulos, formularios, tablas y reportes.
- **CSS3:** diseño adaptable a escritorio y dispositivos móviles.
- **JavaScript:** lógica de la aplicación, validación, almacenamiento, cálculos acústicos, estadística y generación del informe.
- **Leaflet + OpenStreetMap:** mapa interactivo (requiere conexión a Internet).
- **SheetJS:** exportación Excel XLSX (requiere conexión a Internet).

No utiliza Python, Streamlit, Node.js ni servidor propio. Se ejecuta en el navegador y se puede alojar en GitHub Pages.

## Archivos

- `index.html`: estructura e interfaz de SONOAMBIENTAL.
- `styles.css`: estilos, diseño responsive y estilos de impresión.
- `app.js`: gestión de proyectos, campañas, estaciones, mediciones, equipos, cálculos, estadísticas, mapa, exportaciones e informe.
- `plantilla_mediciones.csv`: plantilla para importar mediciones.
- `GUIA_CODIGO_Y_PRESENTACION.md`: explicación de los archivos y orientación para exponer el código fuente.

## Publicar en GitHub Pages

1. Descarga y descomprime el ZIP.
2. Abre tu repositorio `sonoambiental` en GitHub.
3. Selecciona **Add file → Upload files**.
4. Sube los archivos de esta carpeta directamente a la raíz del repositorio. No subas la carpeta contenedora ni el ZIP.
5. Si GitHub pregunta por archivos con el mismo nombre, confirma que deseas reemplazar los archivos anteriores (`index.html`, `styles.css`, `app.js`, `README.md` y `plantilla_mediciones.csv`). Añade también `GUIA_CODIGO_Y_PRESENTACION.md`.
6. Pulsa **Commit changes**.
7. En **Settings → Pages**, conserva `Deploy from a branch`, rama `main` y carpeta `/ (root)`.
8. Espera a que GitHub Pages termine el despliegue y abre la URL del sitio.

## Primer uso

1. Entra a **Proyectos y campañas**.
2. Crea un proyecto con nombre, responsable, ubicación y objetivo.
3. Crea una campaña dentro del proyecto.
4. Registra las estaciones con código, zonificación, periodo y coordenadas UTM.
5. Registra una o varias mediciones por estación.
6. Completa los datos del sonómetro y calibrador; adjunta los certificados PDF si corresponde.
7. Revisa Estadística, Gráficos, Evaluación ECA y Mapa.
8. Genera el informe desde **Informes técnicos**.
9. Descarga un respaldo JSON desde **Base de datos**.

## Funciones implementadas

- Gestión de varios proyectos y campañas.
- Registro, edición y eliminación de estaciones.
- Registro, edición y eliminación de mediciones por estación.
- Parámetros: LAeqT, Lmax, Lmin, L10, L50, L90 y ruido de fondo.
- Coordenadas UTM, zona, hemisferio, datum y altitud.
- Condiciones meteorológicas por medición.
- Datos de sonómetro y calibrador, vigencia declarada y adjunto PDF local.
- Promedio energético de LAeqT ponderado por duración:

  `LAeq = 10 log10(Σ(tᵢ × 10^(Lᵢ/10)) / Σtᵢ)`

- Estadística descriptiva: n, promedio energético, mediana, desviación estándar, mínimo, máximo, rango e intervalo aproximado del 95 %.
- Estadística inferencial exploratoria: ANOVA de un factor, Kruskal–Wallis, Jarque–Bera, Levene y comparaciones por pares mediante t de Welch con corrección de Holm.
- Gráficos de LAeqT, indicadores acústicos, horario y distribución.
- Comparación de LAeqT energético con el ECA según zonificación y horario.
- Mapa Leaflet/OpenStreetMap con conversión UTM WGS84.
- Importación CSV y Excel XLSX (si SheetJS está disponible), exportación CSV y XLSX, respaldo/restauración JSON.
- Informe técnico imprimible y guardable como PDF desde el navegador.

## Límites y advertencias técnicas

1. **Almacenamiento:** los datos del proyecto se guardan en `localStorage` del navegador. Los certificados PDF se guardan en `IndexedDB`; no se incluyen en el respaldo JSON y deben descargarse por separado si se trasladan a otro navegador. No hay base de datos en la nube, autenticación, colaboración multiusuario ni sincronización entre dispositivos.
2. **Respaldos:** exporta JSON con frecuencia. Borrar los datos del navegador, usar modo privado o cambiar de dispositivo puede hacer que los datos locales no estén disponibles.
3. **Certificados:** el estado se calcula con la fecha de vigencia ingresada. La aplicación no autentica certificados ni comprueba su trazabilidad con el laboratorio.
4. **Estadística:** las pruebas implementadas son herramientas exploratorias. Jarque–Bera es un diagnóstico global aproximado; Levene utiliza desviaciones respecto a la mediana. La prueba t de Welch por pares y la corrección de Holm no sustituyen una revisión del diseño, independencia, tamaños de muestra y selección del método. Los intervalos de confianza mostrados usan aproximación normal de 1,96 y no son intervalos t exactos para muestras pequeñas.
5. **Kruskal–Wallis:** se calcula como prueba global; no se implementó post hoc no paramétrico por pares.
6. **ECA:** se compara el promedio energético de LAeqT con el valor de referencia incorporado. Lmax, Lmin, L10, L50, L90 y ruido de fondo se muestran como parámetros complementarios, no como criterios autónomos de cumplimiento.
7. **Normativa:** verifica la versión normativa vigente, zonificación oficial, horarios, protocolo de medición y criterios aplicables al proyecto antes de emitir un informe oficial.
8. **Mapa:** la conversión UTM está implementada para WGS84. Si los datos están en PSAD56 u otro datum, deben transformarse correctamente antes de mapearlos. No se inventan coordenadas.
9. **Conexión:** el núcleo funciona sin backend. El mapa, las fuentes de Google Fonts y la exportación XLSX usan recursos externos y requieren conexión a Internet.
10. **PDF:** el informe se abre en una ventana imprimible. Selecciona “Guardar como PDF” en el diálogo de impresión.

## Marco normativo de referencia

Decreto Supremo N.º 085-2003-PCM, Reglamento de Estándares Nacionales de Calidad Ambiental para Ruido. Los valores incorporados en la aplicación son:

| Zonificación | Diurno (dBA) | Nocturno (dBA) |
|---|---:|---:|
| Protección especial | 50 | 40 |
| Residencial | 60 | 50 |
| Comercial | 70 | 60 |
| Industrial | 80 | 70 |

La aplicación es una herramienta de apoyo. La revisión, interpretación y aprobación del informe corresponden al profesional responsable.
