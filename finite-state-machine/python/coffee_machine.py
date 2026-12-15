"""Automat do kawy bez biblioteki – ręcznie napisane przejścia stanów.

Odpowiednik CoffeeMachine.cs.
"""

from enum import Enum


class CoffeeMachineState(Enum):
    OFF = "Off"
    READY = "Ready"
    BROKEN = "Broken"


class CoffeeMachine:
    def __init__(self) -> None:
        self.state = CoffeeMachineState.OFF

    def turn_on(self) -> None:
        if self.state == CoffeeMachineState.OFF:
            self.state = CoffeeMachineState.READY
        else:
            raise RuntimeError("Cannot turn on the coffee machine.")

    def turn_off(self) -> None:
        if self.state == CoffeeMachineState.OFF:
            return

        if self.state == CoffeeMachineState.READY:
            self.state = CoffeeMachineState.OFF
        else:
            raise RuntimeError("Cannot turn off the coffee machine.")

    def fail(self) -> None:
        if self.state in (CoffeeMachineState.OFF, CoffeeMachineState.READY):
            self.state = CoffeeMachineState.BROKEN
        else:
            raise RuntimeError("Coffee machine is already broken.")

    def repair(self) -> None:
        if self.state == CoffeeMachineState.BROKEN:
            self.state = CoffeeMachineState.OFF
        else:
            raise RuntimeError("Coffee machine is not broken.")
