"""La hoja 'Alimentos IPC Vs SIPSA_A' puede venir desplazada horizontalmente."""
import pandas as pd
import pytest

from sipsa_abastecimiento.pipelines.preparation.nodes import _leer_hoja_priorizados


@pytest.mark.parametrize("vacias", [1, 2])
def test_lee_hoja_con_distinto_desplazamiento(tmp_path, vacias):
    filas = [
        [None, None, None, None],
        ["Artículo IPC", None, "IPC", "SIPSA"],
        ["PAPA", None, "PAPA", "Papa única"],
        ["AJO", None, "AJO", "Ajo"],
    ]
    ruta = tmp_path / "entrada.xlsx"
    pd.DataFrame([[None] * vacias + f for f in filas]).to_excel(
        ruta, sheet_name="Alimentos IPC Vs SIPSA_A", header=False, index=False
    )

    articulos, mapping = _leer_hoja_priorizados(ruta)

    assert articulos == ["PAPA", "AJO"]
    assert mapping == [("Papa única", "PAPA"), ("Ajo", "AJO")]
