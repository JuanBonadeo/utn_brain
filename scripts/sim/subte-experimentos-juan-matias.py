# Dos experimentos de producción en el mismo modelo (2026-12-09): PeatonalCorridasJuan (días 1-15) y
# PeatonalCorridasMatias (días 16-30), E0 contra E1, en serie, cada uno con su CSV. Reemplazan a
# PeatonalCorridasApareadas. Se corre una vez con AnyLogic cerrado.
import re
from pathlib import Path
ALP = Path(__file__).resolve().parents[2] / "materias/SIM/entregables/TPI/subte/SubteConstitucion.alp"
s = ALP.read_text(encoding="utf-8")
i = s.find("<Name><![CDATA[PeatonalCorridasApareadas]]></Name>"); assert i > 0
a = s.rfind("<ParamVariationExperiment", 0, i); b = s.find("</ParamVariationExperiment>", i) + len("</ParamVariationExperiment>")
orig = s[a:b]
ids = [int(x) for x in re.findall(r"<Id>(\d+)</Id>", s)]; nid = iter(range(max(ids) + 1, max(ids) + 10000))

def configurar(t, nombre, base, archivo, dias):
    t = t.replace("<Name><![CDATA[PeatonalCorridasApareadas]]></Name>", f"<Name><![CDATA[{nombre}]]></Name>", 1)
    fi = t.find("<RangeVariationParamValue>"); ff, rest = t[:fi], t[fi:]
    for x, y in [("20260923L + index / 2", f"{base}L + index / 2"), ('"corridas_peatonales.csv"', f'"{archivo}"')]:
        assert ff.count(x) == 1, x; ff = ff.replace(x, y)
    t = ff + rest
    assert t.count("<NumberOfRuns>60</NumberOfRuns>") == 1; t = t.replace("<NumberOfRuns>60</NumberOfRuns>", "<NumberOfRuns>30</NumberOfRuns>")
    viejo = "Producción E0 contra E1 con tres accesos - días 1 a 30 (semillas 20260923-20260952)"
    assert viejo in t; t = t.replace(viejo, f"{nombre}: E0 contra E1, días {dias} (semillas {base}-{base + 14})")
    return t

juan = configurar(orig, "PeatonalCorridasJuan", 20260923, "corridas_peatonales.csv", "1 a 15")
mati = configurar(orig, "PeatonalCorridasMatias", 20260938, "corridas_peatonales_matias.csv", "16 a 30")
# Ids nuevos en el clon, salvo las referencias a parámetros (Freeform/RangeVariation) y los marcadores 0.
partes = re.split(r"(<FreeformParamValue>.*?</FreeformParamValue>|<RangeVariationParamValue>.*?</RangeVariationParamValue>)", mati, flags=re.S)
partes = [p if p.startswith(("<FreeformParamValue>", "<RangeVariationParamValue>")) else re.sub(r"<Id>([1-9]\d*)</Id>", lambda m: f"<Id>{next(nid)}</Id>", p) for p in partes]
mati = "".join(partes)
s = s[:a] + juan + "\n\t\t" + mati + s[b:]
ALP.write_text(s, encoding="utf-8"); print("ok")
