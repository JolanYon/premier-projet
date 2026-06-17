# Premier Projet

Un petit utilitaire Python pour calculer des statistiques simples sur une liste de nombres.

## Utilisation

```python
from stats import moyenne, maximum, minimum

nombres = [4, 8, 15, 16, 23, 42]
print(moyenne(nombres))   # 18.0
print(maximum(nombres))   # 42
print(minimum(nombres))   # 4
```

## Lancer les tests

```bash
python -m pytest tests/
```
