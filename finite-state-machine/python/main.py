"""Demo: odpowiednik Program.cs."""

from coffee_machine_fsm import CoffeeMachineFSM

GREEN = "\033[32m"
RESET = "\033[0m"


def main() -> None:
    coffee_machine = CoffeeMachineFSM()

    print(f"{GREEN}{coffee_machine.to_mermaid_graph()}{RESET}")

    print(coffee_machine.state)  # Off

    coffee_machine.turn_off()
    coffee_machine.turn_off()

    coffee_machine.turn_on()
    print(coffee_machine.state)  # Ready

    coffee_machine.fail()
    print(coffee_machine.state)  # Broken

    coffee_machine.repair()
    print(coffee_machine.state)  # Off

    coffee_machine.turn_on()
    print(coffee_machine.state)  # Ready


if __name__ == "__main__":
    main()
