# Guía del código fuente de SONOAMBIENTAL v2.0

## 1. Lenguajes utilizados

### HTML5 — `index.html`
Define la estructura de la aplicación: menú lateral, panel principal, formularios, tablas, secciones de estadística, gráficos, evaluación ECA, mapa e informes. Cada módulo se identifica mediante secciones con el prefijo `view-`.

### CSS3 — `styles.css`
Controla la presentación: paleta verde, tarjetas, tipografía, tablas, formularios, distribución adaptable a pantallas pequeñas y estilos para impresión.

### JavaScript — `app.js`
Contiene la lógica funcional. No es un archivo de ejemplo: gestiona los datos y ejecuta las operaciones de la aplicación.

## 2. Organización de datos

El estado principal se guarda como un objeto JavaScript con esta estructura conceptual:

```javascript
{
  version: 2,
  projects: [
    {
      id: "identificador",
      name: "Nombre del proyecto",
      campaigns: [
        {
          id: "identificador",
          name: "Campaña de monitoreo",
          stations: [],
          records: [],
          equipment: {
            soundMeter: {},
            calibrator: {}
          }
        }
      ]
    }
  ],
  activeProjectId: "...",
  activeCampaignId: "..."
}
```

Los datos de proyecto, campaña, estaciones y mediciones se serializan en `localStorage` mediante `JSON.stringify`. Los certificados PDF se guardan en `IndexedDB` para no convertir archivos binarios grandes en texto dentro del almacenamiento principal.

## 3. Funciones relevantes de `app.js`

| Función | Responsabilidad |
|---|---|
| `loadState()` | Recupera el estado guardado en el navegador. |
| `persist()` | Guarda el estado actual en `localStorage`. |
| `energyMean(records)` | Calcula el promedio energético de LAeqT ponderado por duración. |
| `ecaFor(zone, period)` | Obtiene el límite ECA incorporado según zona y periodo. |
| `stationSummary(group)` | Resume mediciones y calcula el contraste por estación. |
| `anova(groups)` | Calcula ANOVA de un factor y valor p. |
| `kruskal(groups)` | Calcula Kruskal–Wallis con corrección por empates. |
| `jarqueBera(arr)` | Diagnóstico exploratorio de normalidad mediante asimetría y curtosis. |
| `levene(groups)` | Contraste exploratorio de homogeneidad de varianzas. |
| `welchT(a,b)` | Comparación de dos grupos con t de Welch. |
| `holm(ps)` | Ajuste de valores p mediante el procedimiento de Holm. |
| `utmToLatLon(...)` | Conversión de coordenadas UTM WGS84 a latitud y longitud. |
| `renderMap()` | Representa las estaciones en Leaflet/OpenStreetMap. |
| `exportJSON()` / `importJSON(file)` | Crea y restaura respaldos completos. |
| `exportCSV()` / `importCSV(file)` | Exporta e importa mediciones tabulares. |
| `reportHtml()` | Construye el contenido del informe técnico. |
| `generateReport()` | Abre el informe para imprimirlo o guardarlo como PDF. |

## 4. Fórmula de promedio energético

Los decibelios son una magnitud logarítmica. Para mediciones de diferente duración se utiliza:

`LAeq = 10 × log10( Σ(tᵢ × 10^(Lᵢ/10)) / Σtᵢ )`

Donde `Lᵢ` es el nivel equivalente de cada medición y `tᵢ` es su duración. No se debe calcular el promedio aritmético directo de niveles en dBA para obtener el promedio energético.

## 5. Evaluación ECA

La aplicación usa el promedio energético de LAeqT para comparar con los valores ECA incorporados por zonificación y periodo. Los indicadores Lmax, Lmin, L10, L50, L90 y ruido de fondo se reportan como información complementaria.

## 6. Estadística inferencial y límites

Se implementan ANOVA de un factor y Kruskal–Wallis como contrastes globales. Se incluyen diagnósticos exploratorios Jarque–Bera y Levene, además de comparaciones t de Welch por pares con ajuste de Holm. La salida no reemplaza el análisis del diseño de muestreo ni la revisión de independencia, valores atípicos, tamaños de muestra y supuestos. Los intervalos de confianza del cuadro descriptivo son aproximaciones normales, no intervalos t exactos para muestras pequeñas. No se implementa post hoc no paramétrico después de Kruskal–Wallis.

## 7. Guion breve para explicar al docente

“SONOAMBIENTAL está programado con HTML5, CSS3 y JavaScript. HTML construye la estructura de los módulos y formularios; CSS define la presentación visual; y JavaScript implementa la lógica de registro, validación, almacenamiento y procesamiento. El programa agrupa mediciones por estación, calcula el promedio energético ponderado por duración, resume los parámetros acústicos y ejecuta pruebas estadísticas exploratorias. Después compara el LAeqT con el ECA correspondiente a la zonificación y horario, y genera un informe imprimible. El código fuente está organizado en `index.html`, `styles.css` y `app.js`, y se publica mediante GitHub Pages.”

## 8. Cómo mostrar el código en GitHub

- `index.html`: abrir el archivo y mostrar la estructura de la interfaz.
- `styles.css`: mostrar variables de color, tarjetas, formularios y media queries.
- `app.js`: buscar las funciones `energyMean`, `anova`, `kruskal`, `utmToLatLon`, `renderECA` y `reportHtml`.

No se debe afirmar que la aplicación tiene base de datos en la nube, inteligencia artificial integrada, autenticación, sincronización multiusuario o validación automática de certificados: estas funciones no están incluidas en esta versión.
