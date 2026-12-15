"""Automat do kawy jako maszyna stanów oparta o bibliotekę python-statemachine.

Odpowiednik CoffeeMachineFSM.cs (w oryginale: Stateless).
https://github.com/fgmacedo/python-statemachine
"""

from statemachine import State, StateMachine
from statemachine.contrib.diagram import MermaidGraphMachine


class CoffeeMachineFSM(StateMachine):
    # Stany (nazwa wyświetlana podana jako pierwszy argument).
    off = State("Off", initial=True)
    ready = State("Ready")
    broken = State("Broken")

    # Przejścia (zdarzenia).
    turn_on = off.to(ready)
    # TurnOff: Ready -> Off, a w stanie Off pętla bez zmiany stanu (zgodnie z README).
    turn_off = ready.to(off) | off.to.itself()
    fail = off.to(broken) | ready.to(broken)
    repair = broken.to(off)

    @property
    def state(self) -> str:
        """Nazwa bieżącego stanu, np. "Off", "Ready" lub "Broken"."""
        return next(iter(self.configuration)).name

    def to_mermaid_graph(self) -> str:
        return MermaidGraphMachine(self).get_mermaid()
