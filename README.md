# pw-mini-projekt-zespolowy-2026

Mini-projekty zespołowe z przedmiotu. Repozytorium zawiera przykłady modelowania
zachowania systemów za pomocą maszyn stanów (FSM).

## Zawartość

| Katalog | Opis |
|---------|------|
| [`finite-state-machine/src`](finite-state-machine/src/README.md) | Projekt konsolowy **.NET 10** z automatem do kawy (biblioteka `Stateless`). |
| [`finite-state-machine/python`](finite-state-machine/python/README.md) | Ten sam automat w **Pythonie** (biblioteka [python-statemachine](https://github.com/fgmacedo/python-statemachine)), z testami pytest. |

Automat do kawy ma trzy stany: `Off`, `Ready`, `Broken` i cztery operacje:
`TurnOn`, `TurnOff`, `Fail`, `Repair`. Szczegóły i diagram są w README każdego projektu.

## Uruchomienie

### .NET

```bash
cd finite-state-machine/src
dotnet run
```

### Python

```bash
cd finite-state-machine/python
python3 -m venv .venv
source .venv/bin/activate
pip install "python-statemachine>=3.2" pytest

python main.py   # demo
pytest           # testy
```

## Wymagania

- .NET SDK 10 (wersja .NET)
- Python 3.10 lub nowszy (wersja Python)
