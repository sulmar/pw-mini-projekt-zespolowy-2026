import pytest
from statemachine.exceptions import TransitionNotAllowed

from coffee_machine import CoffeeMachine
from coffee_machine_fsm import CoffeeMachineFSM


# --- CoffeeMachineFSM (python-statemachine) ---------------------------------

def test_initial_state_is_off():
    assert CoffeeMachineFSM().state == "Off"


def test_turn_on_from_off_goes_to_ready():
    m = CoffeeMachineFSM()
    m.turn_on()
    assert m.state == "Ready"


def test_turn_off_from_off_is_noop():
    m = CoffeeMachineFSM()
    m.turn_off()
    assert m.state == "Off"


def test_turn_off_from_ready_goes_to_off():
    m = CoffeeMachineFSM()
    m.turn_on()
    m.turn_off()
    assert m.state == "Off"


@pytest.mark.parametrize("start_events", [[], ["turn_on"]])
def test_fail_from_off_or_ready_goes_to_broken(start_events):
    m = CoffeeMachineFSM()
    for event in start_events:
        getattr(m, event)()
    m.fail()
    assert m.state == "Broken"


def test_repair_goes_to_off_and_requires_turn_on_again():
    m = CoffeeMachineFSM()
    m.fail()
    m.repair()
    assert m.state == "Off"
    m.turn_on()
    assert m.state == "Ready"


@pytest.mark.parametrize(
    "start_events, event",
    [
        ([], "repair"),          # Off -> repair niedozwolone
        (["turn_on"], "repair"),  # Ready -> repair niedozwolone
        (["turn_on"], "turn_on"),  # Ready -> turn_on niedozwolone
        (["fail"], "turn_on"),   # Broken -> turn_on niedozwolone
        (["fail"], "turn_off"),  # Broken -> turn_off niedozwolone
        (["fail"], "fail"),      # Broken -> fail niedozwolone
    ],
)
def test_invalid_transitions_raise(start_events, event):
    m = CoffeeMachineFSM()
    for e in start_events:
        getattr(m, e)()
    with pytest.raises(TransitionNotAllowed):
        getattr(m, event)()


def test_mermaid_graph_contains_all_transitions():
    graph = CoffeeMachineFSM().to_mermaid_graph()
    assert "stateDiagram-v2" in graph
    assert "off --> ready : Turn on" in graph
    assert "ready --> broken : Fail" in graph
    assert "broken --> off : Repair" in graph


# --- CoffeeMachine (ręczna implementacja) -----------------------------------

def test_manual_full_cycle():
    m = CoffeeMachine()
    m.turn_off()
    m.turn_on()
    m.fail()
    m.repair()
    m.turn_on()
    assert m.state.value == "Ready"


def test_manual_invalid_transitions_raise():
    m = CoffeeMachine()
    with pytest.raises(RuntimeError):
        m.repair()
    m.fail()
    with pytest.raises(RuntimeError):
        m.fail()
    with pytest.raises(RuntimeError):
        m.turn_on()
