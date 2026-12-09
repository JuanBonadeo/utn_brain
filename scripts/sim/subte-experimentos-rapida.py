# Validación rápida con el modelo de tres accesos (2026-12-09): PeatonalRapidaJuan (días 1-15) y
# PeatonalRapidaMatias (días 16-30) corren E3 (20 molinetes) y E13 (22) con validación triangular (1,5; 1,8; 2,5) s,
# mismas semillas que PeatonalCorridasJuan/Matias (números comunes con E0 y E1). Se corre una vez con AnyLogic cerrado.
import re
from pathlib import Path
ALP = Path(__file__).resolve().parents[2] / "materias/SIM/entregables/TPI/subte/SubteConstitucion.alp"
s = ALP.read_text(encoding="utf-8")
assert "PeatonalRapidaJuan" not in s, "ya aplicado"
ids = [int(x) for x in re.findall(r"<Id>(\d+)</Id>", s)]; nid = iter(range(max(ids) + 1, max(ids) + 10000))

def pid(nombre):  # Id del parámetro de MainPeatonal
    i = s.find(f"<Name><![CDATA[{nombre}]]></Name>"); a = s.rfind("<Variable", 0, i)
    return re.search(r"<Id>(\d+)</Id>", s[a:i]).group(1)
P = {n: pid(n) for n in ("servicioPedSeg", "servicioMinPedSeg", "servicioMaxPedSeg", "archivoSalidaPed")}

def bloque(nombre):
    i = s.find(f"<Name><![CDATA[{nombre}]]></Name>"); a = s.rfind("<ParamVariationExperiment", 0, i)
    return a, s.find("</ParamVariationExperiment>", i) + len("</ParamVariationExperiment>")

def rapida(fuente, nombre, archivo):
    a, b = bloque(fuente); t = s[a:b]
    t = t.replace(f"<Name><![CDATA[{fuente}]]></Name>", f"<Name><![CDATA[{nombre}]]></Name>", 1)
    nuevo = {P["servicioPedSeg"]: "1.8", P["servicioMinPedSeg"]: "1.5", P["servicioMaxPedSeg"]: "2.5", P["archivoSalidaPed"]: f'"{archivo}"'}
    hechos = set()
    def cambiar(m):
        blk = m.group(0); pid_ = re.search(r"<Id>(\d+)</Id>", blk).group(1)
        if pid_ in nuevo:
            blk2 = re.sub(r"<Code><!\[CDATA\[.*?\]\]></Code>", f"<Code><![CDATA[{nuevo[pid_]}]]></Code>", blk, count=1, flags=re.S)
            assert blk2 != blk or nuevo[pid_] in blk, pid_; hechos.add(pid_); return blk2
        return blk
    fi = t.find("<RangeVariationParamValue>")
    ff = re.sub(r"<FreeformParamValue>.*?</FreeformParamValue>", cambiar, t[:fi], flags=re.S)
    assert hechos == set(nuevo), (nombre, hechos)
    t = ff + t[fi:]
    t = t.replace(f"{fuente}: E0 contra E1", f"{nombre}: E3 contra E13 (validación rápida)")
    partes = re.split(r"(<FreeformParamValue>.*?</FreeformParamValue>|<RangeVariationParamValue>.*?</RangeVariationParamValue>)", t, flags=re.S)
    return "".join(p if p.startswith(("<FreeformParamValue>", "<RangeVariationParamValue>")) else re.sub(r"<Id>([1-9]\d*)</Id>", lambda m: f"<Id>{next(nid)}</Id>", p) for p in partes)

nuevos = rapida("PeatonalCorridasJuan", "PeatonalRapidaJuan", "corridas_peatonales_rapida.csv") + "\n\t\t" + \
         rapida("PeatonalCorridasMatias", "PeatonalRapidaMatias", "corridas_peatonales_rapida_matias.csv")
a, b = bloque("PeatonalCorridasMatias")
s = s[:b] + "\n\t\t" + nuevos + s[b:]
ALP.write_text(s, encoding="utf-8"); print("ok")
