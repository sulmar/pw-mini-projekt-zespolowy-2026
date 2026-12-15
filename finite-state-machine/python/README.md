# CoffeeMachineDemo (Python)

Odpowiednik projektu `src/` (.NET 10) w Pythonie. Automat do kawy jako maszyna stanów,
zbudowany na bibliotece [python-statemachine](https://github.com/fgmacedo/python-statemachine).

## Stany i operacje

Stany, zasady działania i diagram są takie same jak w [`../src/README.md`](../src/README.md):

| Stan     | Opis                          |
|----------|-------------------------------|
| `Off`    | wyłączony – stan początkowy   |
| `Ready`  | włączony i gotowy do pracy    |
| `Broken` | uszkodzony, wymaga naprawy    |

| Metoda (zdarzenie) | Dozwolony stan początkowy | Stan po operacji | Zachowanie w innych stanach                 |
|--------------------|---------------------------|------------------|---------------------------------------------|
| `turn_on()`        | Off                       | Ready            | wyjątek `TransitionNotAllowed`              |
| `turn_off()`       | Ready                     | Off              | Off: brak zmiany stanu; Broken: wyjątek     |
| `fail()`           | Off, Ready                | Broken           | Broken: wyjątek `TransitionNotAllowed`      |
| `repair()`         | Broken                    | Off              | Off/Ready: wyjątek `TransitionNotAllowed`   |

Definicja automatu (`coffee_machine_fsm.py`):

```python
class CoffeeMachineFSM(StateMachine):
    off = State("Off", initial=True)
    ready = State("Ready")
    broken = State("Broken")

    turn_on = off.to(ready)
    turn_off = ready.to(off) | off.to.itself()
    fail = off.to(broken) | ready.to(broken)
    repair = broken.to(off)
```

## Pliki

- `coffee_machine_fsm.py` – automat oparty o `python-statemachine` (odpowiednik `CoffeeMachineFSM.cs`).
- `coffee_machine.py` – ręczna implementacja bez biblioteki (odpowiednik `CoffeeMachine.cs`).
- `main.py` – demo (odpowiednik `Program.cs`).
- `tests/test_coffee_machine.py` – testy pytest dla obu wersji.
- `pyproject.toml` – zależności projektu.

## Uruchomienie

Z katalogu `finite-state-machine/python`:

```bash
python -m venv .venv
source .venv/bin/activate
pip install "python-statemachine>=3.2" pytest

python main.py      # demo
pytest              # testy
```

Oczekiwany wynik demo (po wydrukowaniu diagramu Mermaid):

```
Off
Ready
Broken
Off
Ready
```

## Różnice względem wersji .NET

- Biblioteka `python-statemachine` zamiast `Stateless`. Stan odczytuje się przez właściwość `state`,
  która zwraca nazwę stanu (`"Off"`, `"Ready"`, `"Broken"`).
- Niedozwolone przejście zgłasza `statemachine.exceptions.TransitionNotAllowed` (w .NET `InvalidOperationException`).
- W wersji .NET przejście `TurnOff` ze stanu Off jest zakomentowanym `Ignore`, więc w Stateless zgłaszałoby wyjątek.
  Tutaj zgodnie z `README.md` jest to pętla bez zmiany stanu, dlatego `main.py` (dwa wywołania `turn_off()` na początku)
  działa bez błędu.
