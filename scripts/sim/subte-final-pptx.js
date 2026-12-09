// Presentación final del TPI Subte Constitución (Simulación 2026): 8 diapositivas, 3:00 estricto, grabada en Meet
// sobre Google Slides. Sigue el orden de los puntos obligatorios de la consigna del 07/12: caso, sistema real, modelo,
// indicadores, escenarios, indicadores por escenario, test de medias y conclusiones.
// Uso, desde la raíz del repo:  node scripts/sim/subte-final-pptx.js
// Sale en materias/SIM/entregables/TPI/subte/entregas/2026-12-09-final/TPI_Subte_Final.pptx. El archivo se importa a
// Google Slides (Archivo > Importar diapositivas, o subirlo a Drive y abrirlo con Presentaciones). Las notas de cada
// diapositiva salen de 17-guion-final.md. Los números salen de informe/generado/valores.tex (resultados_informe.py):
// volver a correr este script después de cargar las 30 réplicas.
const fs = require("fs");
const path = require("path");
const pptxgen = require("pptxgenjs");

const RAIZ = path.resolve(__dirname, "..", "..");
const SIM = path.join(RAIZ, "materias", "SIM");
const TPI = path.join(SIM, "entregables", "TPI", "subte");
const FIGS = path.join(SIM, "figs");
const ENTREGA = path.join(TPI, "entregas", "2026-12-09-final");
const SALIDA = path.join(ENTREGA, "TPI_Subte_Final.pptx");
const LOGO_UTN = path.join(SIM, "entregables", "TPI", "caser", "video", "img", "logo-utn.png"); // 1227 x 319 px
const fig = (n) => path.join(FIGS, n);
const existe = (p) => fs.existsSync(p);

// Se escriben a mano, aplicando la regla de decisión del paso 7 a los resultados de las 30 réplicas. null = pendiente.
const RECOMENDACION = "Habilitar ya los 22 molinetes (E1): no hay que instalar nada y supera a validar rápido solo (E3). Con las dos medidas (E13) el P90 baja de 25,7 a 9,5 s y casi nadie espera más de 30 s.";
const LECTURA_TEST = "Los nueve intervalos quedan enteros por debajo de 0: las tres alternativas mejoran las tres medidas. Entre ellas, E13 supera a E1 y E1 a E3.";

const COL = { tinta: "1F2733", noche: "16223A", lineaC: "1F5FBF", flujo: "D9531E", hall: "E9E4D8", gris: "6B7480",
  claro: "F3F4F6", verde: "15803D", rojo: "B91C1C", blanco: "FFFFFF" };
const FUENTE = "Calibri";

// ---------- datos ----------
function leerValores() {
  const p = path.join(TPI, "informe", "generado", "valores.tex");
  if (!existe(p)) return null;
  const v = {};
  const re = /\\newcommand\{\\(\w+)\}\{(.*)\}\s*$/gm;
  const txt = fs.readFileSync(p, "utf8");
  let m;
  while ((m = re.exec(txt))) {
    if (m[2].includes("pendiente")) continue;
    v[m[1]] = m[2].replace(/\\num\{([^}]*)\}/g, "$1").replace(/~\\%/g, "").replace(/\\%/g, "").trim();
  }
  return v;
}

function leerGuion() {
  const txt = fs.readFileSync(path.join(ENTREGA, "17-guion-final.md"), "utf8");
  const partes = txt.split(/^## /m).slice(1).filter((s) => /^\d:\d\d/.test(s));
  return partes.map((s) => {
    const [cab, ...resto] = s.split("\n");
    const cuerpo = resto.filter((l) => l.trim()).map((l) => l.replace(/^> ?/, "INDICACIÓN: ")).join("\n").trim();
    return { cab: cab.trim(), cuerpo };
  });
}

const V = leerValores();
const GUION = leerGuion();
const nota = (k) => GUION.filter((g) => g.cab.includes(k)).map((g) => `[${g.cab}]\n${g.cuerpo}`).join("\n\n");
const crudo = (k) => (V && V[k] !== undefined ? parseFloat(V[k]) : NaN);
const coma = (x, d) => x.toFixed(d).replace(".", ",").replace("-", "−");
const seg = (k, d = 1) => (Number.isNaN(crudo(k)) ? "[pend.]" : coma(crudo(k), d));
const pct = (k, d = 1) => (Number.isNaN(crudo(k)) ? "[pend.]" : `${coma(crudo(k) * 100, d)} %`);
const N = V && V.nPares ? V.nPares : "[N]";
const ESC = [["E0", "EO"], ["E1", "EI"], ["E3", "ET"], ["E13", "EIT"]];

// ---------- presentación ----------
const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625 in
pres.title = "Molinetes de Constitución, Línea C";
pres.author = "Bonadeo, Estevez";
pres.theme = { headFontFace: FUENTE, bodyFontFace: FUENTE };

pres.defineSlideMaster({
  title: "CONTENIDO",
  background: { color: COL.blanco },
  objects: [
    { rect: { x: 0, y: 0, w: 0.12, h: 5.625, fill: { color: COL.lineaC } } },
    { image: { x: 0.45, y: 5.12, w: 0.3 * 1227 / 319, h: 0.3, path: LOGO_UTN } },
    { text: { text: "TPI Simulación 2026 · Bonadeo, Estevez · Molinetes de Constitución", options: { x: 2.0, y: 5.12,
      w: 6.6, h: 0.3, fontFace: FUENTE, fontSize: 10, color: COL.gris, align: "right", valign: "middle" } } },
  ],
  slideNumber: { x: 9.1, y: 5.12, w: 0.5, h: 0.3, fontFace: FUENTE, fontSize: 10, color: COL.gris, align: "right" },
});

function titulo(s, texto, sub) {
  s.addText(texto, { x: 0.45, y: 0.25, w: 9.1, h: 0.6, fontFace: FUENTE, fontSize: 26, bold: true, color: COL.tinta,
    margin: 0, valign: "middle" });
  if (sub) s.addText(sub, { x: 0.45, y: 0.82, w: 9.1, h: 0.35, fontFace: FUENTE, fontSize: 14, color: COL.gris,
    margin: 0, valign: "top" });
}

function tamPng(p) {
  const b = fs.readFileSync(p);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}

function imagen(s, archivo, x, y, wMax, hMax) {
  if (!existe(archivo)) {
    s.addText(`Falta ${path.basename(archivo)}`, { x, y, w: wMax, h: hMax, fontFace: FUENTE, fontSize: 12,
      color: COL.rojo, align: "center", valign: "middle", fill: { color: COL.claro } });
    return;
  }
  const { w: ancho, h: alto } = tamPng(archivo);
  const r = Math.min(wMax / ancho, hMax / alto);
  const w = ancho * r, h = alto * r;
  s.addImage({ path: archivo, x: x + (wMax - w) / 2, y: y + (hMax - h) / 2, w, h });
}

function vinetas(s, items, x, y, w, h, tam = 16) {
  s.addText(items.map((t, i) => ({ text: t, options: { bullet: { indent: 14 }, breakLine: i < items.length - 1,
    paraSpaceAfter: 8 } })), { x, y, w, h, fontFace: FUENTE, fontSize: tam, color: COL.tinta, valign: "top", margin: 2 });
}

const cab = (t) => ({ text: t, options: { bold: true, color: COL.blanco, fill: { color: COL.lineaC }, align: "center" } });
const TABLA = { fontFace: FUENTE, color: COL.tinta, border: { type: "solid", pt: 0.75, color: "D1D5DB" }, valign: "middle" };

// 1. Caso de negocio
{
  const s = pres.addSlide();
  s.background = { color: COL.noche };
  s.addShape(pres.shapes.RECTANGLE, { x: 0, y: 0, w: 0.12, h: 5.625, fill: { color: COL.flujo } });
  s.addText("Molinetes de Constitución, Línea C", { x: 0.6, y: 0.9, w: 8.8, h: 0.9, fontFace: FUENTE, fontSize: 36,
    bold: true, color: COL.blanco, margin: 0 });
  s.addText("¿Conviene habilitar más molinetes, validar más rápido o las dos cosas?", { x: 0.6, y: 1.8, w: 8.8,
    h: 0.6, fontFace: FUENTE, fontSize: 20, color: "C9D6EE", margin: 0 });
  s.addText([
    { text: "Caso: ", options: { bold: true } },
    { text: "ingreso a la Línea C en Constitución, 07:00 a 09:30 de un día hábil. Tiene las 14 ventanas de 15 min " +
      "con más pasajeros de toda la red. ", options: {} },
    { text: "Problema: ", options: { bold: true } },
    { text: "la cola que se forma en los molinetes.", options: {} },
  ], { x: 0.6, y: 2.7, w: 8.4, h: 1.0, fontFace: FUENTE, fontSize: 16, color: COL.blanco, margin: 0 });
  s.addText("Juan Cruz Bonadeo · Matías Estevez — Simulación 401, UTN FRRo, 2026", { x: 0.6, y: 4.6, w: 8.8, h: 0.4,
    fontFace: FUENTE, fontSize: 13, color: "9FB0CC", margin: 0 });
  s.addNotes(nota("Diapositiva 1"));
}

// 2. Sistema real
{
  const s = pres.addSlide({ masterName: "CONTENIDO" });
  titulo(s, "El sistema real", "Constitución: terminal del Roca y combinación con la Línea C");
  imagen(s, fig("tpi-subte-perfil-demanda.png"), 0.35, 1.3, 5.4, 3.6);
  vinetas(s, [
    "47 trenes del Roca de 07:00 a 09:30: la gente llega en oleadas",
    "Vestíbulo Principal: 20 molinetes operando hoy",
    "En promedio cada molinete está ocupado un tercio del tiempo: con una fórmula M/M/c casi no hay espera",
    "Pero la cola existe y es transitoria → simulación de eventos discretos",
  ], 5.95, 1.35, 3.7, 3.6, 14);
  s.addNotes(nota("Diapositiva 2"));
}

// 3. Modelo de simulación (captura del modelo; si no existe, el plano de acceso)
{
  const s = pres.addSlide({ masterName: "CONTENIDO" });
  titulo(s, "El modelo de simulación", "AnyLogic, Pedestrian Library · sistema terminal");
  vinetas(s, [
    "Del tren al molinete: andén, hall, tres bajadas al subsuelo (dos escaleras mecánicas y las fijas del bloque central), pasillo, elección de cola y validación",
    "Cada réplica es un día hábil real (75 días, mar–jun 2026): validaciones de SBASE y llegadas reales de cada tren",
    "Arranca vacío a las 07:00 y termina cuando sale el último que entró antes de las 09:30",
  ], 0.45, 1.35, 3.6, 3.6, 14);
  const captura = fig("tpi-subte-modelo-espacial.png");
  imagen(s, existe(captura) ? captura : fig("tpi-subte-estacion-niveles.png"), 4.1, 0.95, 5.75, 4.15);
  s.addNotes(nota("Diapositiva 3"));
}

// 4. Indicadores
{
  const s = pres.addSlide({ masterName: "CONTENIDO" });
  titulo(s, "Indicadores de rendimiento", "Una medida por réplica; la media esconde la oleada");
  const filas = [
    [cab("Indicador"), cab("Qué mide")],
    [{ text: "P90 de la espera", options: { bold: true } }, "El 10 % que más espera en la franja"],
    [{ text: "Espera > 30 s", options: { bold: true } }, "Proporción de pasajeros que esperan más de medio minuto"],
    [{ text: "P90 en el pico", options: { bold: true } }, "Lo mismo, solo para quienes llegan de 08:15 a 08:45"],
  ];
  s.addTable(filas, { ...TABLA, x: 0.45, y: 1.4, w: 9.1, colW: [2.6, 6.5], fontSize: 16, rowH: 0.5 });
  s.addText("Secundarios (descriptivos): espera media, largo de cola, cola máxima y utilización de los molinetes.",
    { x: 0.45, y: 3.75, w: 9.1, h: 0.5, fontFace: FUENTE, fontSize: 13, color: COL.gris, margin: 0 });
  s.addNotes(nota("Diapositiva 4"));
}

// 5. Escenarios: original y alternativos
{
  const s = pres.addSlide({ masterName: "CONTENIDO" });
  titulo(s, "Escenario original y alternativos", "Los cuatro usan los mismos días y los mismos pasajeros (números aleatorios comunes)");
  const filas = [
    [cab("Escenario"), cab("Molinetes"), cab("Validación (s)"), cab("Qué representa")],
    [{ text: "E0 · original", options: { bold: true } }, "20", "Triangular (1,8; 2,4; 3,5)", "Situación actual"],
    ["E1", "22", "Triangular (1,8; 2,4; 3,5)", "Habilitar los 22 del vestíbulo"],
    ["E3", "20", "Triangular (1,5; 1,8; 2,5)", "Validación sin contacto (EMV/QR)"],
    ["E13", "22", "Triangular (1,5; 1,8; 2,5)", "Las dos medidas juntas"],
  ];
  s.addTable(filas, { ...TABLA, x: 0.45, y: 1.4, w: 9.1, colW: [1.7, 1.2, 2.5, 3.7], fontSize: 15, rowH: 0.45 });
  s.addNotes(nota("Diapositiva 5"));
}

// 6. Indicadores por escenario
{
  const s = pres.addSlide({ masterName: "CONTENIDO" });
  titulo(s, "Indicadores por escenario", `Media de ${N} días hábiles por escenario`);
  const filas = [[cab("Escenario"), cab("P90 espera (s)"), cab("Espera > 30 s"), cab("P90 pico (s)")]];
  for (const [nom, k] of ESC) {
    filas.push([{ text: nom, options: { bold: true } }, { text: seg(`pNoventa${k}`), options: { align: "center" } },
      { text: pct(`propTreinta${k}`), options: { align: "center" } },
      { text: seg(`picoPNoventa${k}`), options: { align: "center" } }]);
  }
  s.addTable(filas, { ...TABLA, x: 0.45, y: 1.4, w: 5.0, colW: [1.1, 1.3, 1.3, 1.3], fontSize: 14, rowH: 0.5 });
  imagen(s, fig("tpi-subte-res-boxplot.png"), 5.6, 1.25, 4.1, 3.7);
  s.addNotes(nota("Diapositiva 6"));
}

// 7. Test de medias
{
  const s = pres.addSlide({ masterName: "CONTENIDO" });
  titulo(s, "Test de medias: cada alternativa contra E0",
    `t apareado por día · Bonferroni, 9 comparaciones (confianza individual ${V && V.nivelBonferroni ? coma(parseFloat(V.nivelBonferroni), 1) : "99,4"} %)`);
  const medidas = [["PNoventa", "P90 espera (s)", 1, 1], ["PropTreinta", "Espera > 30 s (p. p.)", 100, 1],
    ["PicoPNoventa", "P90 pico (s)", 1, 1]];
  const filas = [[cab("Diferencia vs E0 [IC]"), ...medidas.map((m) => cab(m[1]))]];
  for (const [nom, k] of ESC.slice(1)) {
    const fila = [{ text: nom, options: { bold: true, align: "center" } }];
    for (const [m, , f, d] of medidas) {
      const dif = crudo(`dif${m}${k}`), lo = crudo(`icInf${m}${k}`), hi = crudo(`icSup${m}${k}`);
      const ver = V ? V[`veredicto${m}${k}`] : undefined;
      const txt = Number.isNaN(dif) ? "[pend.]" : `${coma(dif * f, d)}  [${coma(lo * f, d)}; ${coma(hi * f, d)}]`;
      fila.push({ text: txt, options: { align: "center", bold: ver === "mejora" || ver === "empeora",
        color: ver === "mejora" ? COL.verde : ver === "empeora" ? COL.rojo : COL.tinta } });
    }
    filas.push(fila);
  }
  s.addTable(filas, { ...TABLA, x: 0.45, y: 1.4, w: 9.1, colW: [2.2, 2.3, 2.3, 2.3], fontSize: 14, rowH: 0.5 });
  s.addText("Verde: el intervalo queda entero por debajo de 0 (mejora con evidencia estadística). " +
    "Negro: contiene al 0 (no hay evidencia de diferencia).", { x: 0.45, y: 3.55, w: 9.1, h: 0.45, fontFace: FUENTE,
    fontSize: 12, color: COL.gris, margin: 0 });
  s.addText(LECTURA_TEST || "[PENDIENTE: lectura de los nueve intervalos con las 30 réplicas]", { x: 0.45, y: 4.05,
    w: 9.1, h: 0.75, fontFace: FUENTE, fontSize: 16, bold: true, color: LECTURA_TEST ? COL.tinta : COL.rojo, margin: 0 });
  s.addNotes(nota("Diapositiva 7"));
}

// 8. Conclusiones
{
  const s = pres.addSlide({ masterName: "CONTENIDO" });
  titulo(s, "Conclusiones");
  s.addShape(pres.shapes.RECTANGLE, { x: 0.45, y: 1.05, w: 9.1, h: 1.5, fill: { color: COL.hall }, line: { color: COL.hall } });
  s.addText(RECOMENDACION || "[PENDIENTE: recomendación según la regla de decisión, con los intervalos de las 30 réplicas]",
    { x: 0.65, y: 1.1, w: 8.7, h: 1.4, fontFace: FUENTE, fontSize: 18, bold: true,
      color: RECOMENDACION ? COL.tinta : COL.rojo, valign: "middle", margin: 0 });
  s.addText("Desafíos y alcance", { x: 0.45, y: 2.75, w: 9.1, h: 0.35, fontFace: FUENTE, fontSize: 16, bold: true,
    color: COL.flujo, margin: 0 });
  vinetas(s, [
    "Datos: validaciones públicas de SBASE por molinete; plano y llegada real de cada tren pedidos a Trenes Argentinos; el subsuelo no tiene plano y es un supuesto",
    "Acceso: al principio la gente se trababa en las dos escaleras mecánicas y la oleada no llegaba a los molinetes; se agregó la bajada central y el pasillo pasó de 5 a 8 m",
    "La espera real no se midió (se validó el caudal contra SBASE) y el 80 % del Roca es un supuesto: la comparación es más sólida que los valores absolutos",
  ], 0.45, 3.1, 9.1, 1.9, 13);
  s.addNotes(nota("Diapositiva 8"));
}

pres.writeFile({ fileName: SALIDA }).then(() => {
  console.log(`listo: ${SALIDA}`);
  console.log(V ? `resultados desde valores.tex (${V.nPares} pares)` : "SIN resultados: diapositivas 6 a 8 pendientes");
  console.log(`notas: ${GUION.length} secciones del guion`);
  if (!existe(fig("tpi-subte-modelo-espacial.png"))) console.log("aviso: falta la captura tpi-subte-modelo-espacial.png (diapositiva 3 usa el diagrama de niveles)");
});
