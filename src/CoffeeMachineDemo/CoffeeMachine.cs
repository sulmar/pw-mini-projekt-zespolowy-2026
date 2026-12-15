public enum CoffeeMachineState
{
    Off,
    Ready,
    Broken
}

public class CoffeeMachine
{
    public CoffeeMachineState State { get; private set; } = CoffeeMachineState.Off;

    public void TurnOn()
    {
        if (State == CoffeeMachineState.Off)
        {
            State = CoffeeMachineState.Ready;
        }
        else
        {
            throw new InvalidOperationException("Cannot turn on the coffee machine.");
        }
    }

    public void TurnOff()
    {
        if (State == CoffeeMachineState.Off)
        {
            return;
        }

        if (State == CoffeeMachineState.Ready)
        {
            State = CoffeeMachineState.Off;
        }
        else
        {
            throw new InvalidOperationException("Cannot turn off the coffee machine.");
        }
    }

    public void Fail()
    {
        if (State == CoffeeMachineState.Off || State == CoffeeMachineState.Ready)
        {
            State = CoffeeMachineState.Broken;
        }
        else
        {
            throw new InvalidOperationException("Coffee machine is already broken.");
        }
    }

    public void Repair()
    {
        if (State == CoffeeMachineState.Broken)
        {
            State = CoffeeMachineState.Off;
        }
        else
        {
            throw new InvalidOperationException("Coffee machine is not broken.");
        }
    }
}
