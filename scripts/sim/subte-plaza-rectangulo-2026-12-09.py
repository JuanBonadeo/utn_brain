# Plaza de transbordo como un solo rectángulo (2026-12-09): se quita la pared entre las dos escaleras mecánicas
# (X -280, Y 769-915, y los costados interiores de cada escalera) y la bajada central llega entre las mecánicas,
# alineada con las otras dos bocas (X -379). Se aplica a los modelos que se pasen por argumento, con AnyLogic cerrado.
import re, sys
from pathlib import Path
SUBTE = Path(__file__).resolve().parents[2] / "materias/SIM/entregables/TPI/subte"
PT = r"<Point><X>(-?[\d.]+)</X><Y>(-?[\d.]+)</Y>(<Z>-?[\d.]+</Z>)?</Point>"
for nombre in sys.argv[1:] or ["SubteConstitucion.alp", "SubteConstitucion_Matias.alp"]:
    p = SUBTE / nombre; s = p.read_text(encoding="utf-8")
    i = s.find("<Name><![CDATA[plazaTransbordo]]></Name>"); a = s.rfind("<Wall", 0, i); b = s.find("</Wall>", i)
    t = s[a:b]
    X = float(re.search(r"<X>(-?[\d.]+)</X>", t).group(1)); Y = float(re.search(r"<Y>(-?[\d.]+)</Y>", t).group(1))
    puntos = list(re.finditer(PT, t)); assert len(puntos) % 3 == 0
    sacar = {(-386, 769), (-280, 769), (-280, 915), (-386, 915)}
    borrar = []
    for v in range(0, len(puntos), 3):
        q = (X + float(puntos[v].group(1)), Y + float(puntos[v].group(2)))
        if q in sacar: borrar.append((puntos[v].start(), puntos[v + 2].end())); sacar.discard(q)
    assert not sacar, (nombre, sacar)
    for ini, fin in reversed(borrar):
        # quitar también el espacio/salto de línea que precede al primer punto del vértice
        k = t.rfind("<Point>", 0, ini) if False else ini
        while k > 0 and t[k - 1] in " \t\n": k -= 1
        t = t[:k] + t[fin:]
    s = s[:a] + t + s[b:]
    j = s.find("<Name><![CDATA[bocaCentroPlaza]]></Name>"); assert j > 0, nombre
    k = s.find("<X>-272</X><Y>815</Y>", j, j + 400); assert k > 0, nombre
    s = s[:k] + "<X>-379</X><Y>815</Y>" + s[k + len("<X>-272</X><Y>815</Y>"):]
    p.write_text(s, encoding="utf-8"); print("aplicado", nombre)
