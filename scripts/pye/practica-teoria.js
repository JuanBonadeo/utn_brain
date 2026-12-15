#!/usr/bin/env node
// Genera el artifact de práctica de teoría de PYE y el banco en markdown
// a partir de materias/PYE/estudio/final/teoria/banco-practica.json.
//   node scripts/pye/practica-teoria.js
const fs = require("fs");
const path = require("path");

const root = path.join(__dirname, "..", "..");
const dir = path.join(root, "materias", "PYE", "estudio", "final", "teoria");
const src = path.join(dir, "banco-practica.json");
const tpl = path.join(__dirname, "practica-teoria.template.html");

const data = JSON.parse(fs.readFileSync(src, "utf8"));

// Validación mínima
const ids = new Set();
for (const q of data) {
  if (ids.has(q.id)) throw new Error("id repetido: " + q.id);
  ids.add(q.id);
  if (!["vf", "mc", "ms", "dev"].includes(q.t)) throw new Error("tipo inválido: " + q.id);
  if (q.t === "dev") {
    const s = q.crit.reduce((x, c) => x + c.p, 0);
    if (s !== 10) throw new Error(q.id + ": la grilla suma " + s);
  }
  if (q.t === "mc" && !(q.a >= 0 && q.a < q.o.length)) throw new Error(q.id + ": a fuera de rango");
  if (q.t === "ms" && !(Array.isArray(q.a) && q.a.every((i) => i < q.o.length))) throw new Error(q.id + ": a inválido");
  if ((q.t === "mc" || q.t === "ms") && q.n && q.n.length !== q.o.length) throw new Error(q.id + ": n y o distinto largo");
  if (q.t === "vf" && q.a !== 0 && q.a !== 1) throw new Error(q.id + ": vf con a distinto de 0/1");
}

// HTML: JSON embebido en <script>, con < escapado
const json = JSON.stringify(data).replace(/</g, "\\u003c");
const html = fs.readFileSync(tpl, "utf8").replace("/*__DATA__*/[]", json);
fs.writeFileSync(path.join(dir, "practica-teoria.html"), html);

// Markdown legible del banco
const UN = { 1: "Tratamiento de datos", 2: "Probabilidad", 3: "Variables aleatorias y modelos", 4: "Conjuntas, sumas y TCL", 5: "Muestreo e inferencia" };
const TY = { vf: "Verdadero o falso", mc: "Opción múltiple", ms: "Selección múltiple", dev: "Desarrollo" };
const L = "ABCDEF";
const order = ["vf", "mc", "ms", "dev"];
let md = `# Probabilidad y Estadística: banco de práctica de teoría (final)\n\n`;
md += `UTN FRRo · ISI · mesa del 15/12/2026. Generado desde \`banco-practica.json\` con \`node scripts/pye/practica-teoria.js\`; no editar a mano.\n\n`;
md += `Se practica en el artifact (\`practica-teoria.html\`): V/F y opción múltiple se corrigen solas, las de desarrollo las corrige Claude con la grilla. Las marcadas *(inventada)* no salen literales de una fuente.\n\n`;
const cnt = (f) => data.filter(f).length;
md += `**Total:** ${data.length} preguntas · ${cnt((q) => q.t === "vf")} V/F · ${cnt((q) => q.t === "mc" || q.t === "ms")} opción múltiple · ${cnt((q) => q.t === "dev")} desarrollo · ${cnt((q) => q.inv)} inventadas.\n\n`;
for (const u of [1, 2, 3, 4, 5]) {
  const qs = data.filter((q) => q.u === u);
  if (!qs.length) continue;
  md += `## Unidad ${u}: ${UN[u]}\n\n`;
  for (const t of order) {
    const tq = qs.filter((q) => q.t === t);
    if (!tq.length) continue;
    md += `### ${TY[t]}\n\n`;
    tq.forEach((q, i) => {
      const star = q.star ? " " + "★".repeat(q.star) : "";
      md += `**${i + 1}.${star}${q.inv ? " *(inventada)*" : ""}** ${q.q.replace(/\n/g, "  \n")}\n\n`;
      if (t === "vf") md += `- **Respuesta:** ${q.a === 0 ? "Verdadero" : "Falso"}. ${q.why}\n`;
      if (t === "mc" || t === "ms") {
        q.o.forEach((o, k) => (md += `   ${L[k]}) ${o}\n`));
        const ok = Array.isArray(q.a) ? q.a.map((k) => L[k]).join(", ") : L[q.a];
        md += `\n- **Respuesta:** ${ok}. ${q.why}\n`;
      }
      if (t === "dev") {
        md += `- **Respuesta modelo:** ${q.model}\n- **Grilla:**\n`;
        q.crit.forEach((c) => (md += `  - (${c.p} p.) ${c.d}\n`));
      }
      md += `- *Fuente: ${q.src}*\n\n`;
    });
  }
}
fs.writeFileSync(path.join(dir, "banco-practica.md"), md);
console.log(`${data.length} preguntas → practica-teoria.html (${(html.length / 1024).toFixed(0)} KB) y banco-practica.md`);
