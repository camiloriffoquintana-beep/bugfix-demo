# bugfix-demo

Demo minimo de bugfix con `pytest` usando estructura `src/` + `tests/`.

## Que es
Proyecto pequeno para mostrar un flujo simple de calidad: test que falla, fix de codigo, test en verde.

## Como correr
```powershell
python -m pip install pytest
python -m pytest -q
```

## Que demuestra
- `add_positive(a, b)` suma cuando ambos valores son >= 0.
- Si hay negativos, lanza `ValueError`.
- Suite de tests con casos validos y de error.

Licencia: MIT
