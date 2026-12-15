using Stateless;
using Stateless.Graph;

// FSM Python: https://github.com/fgmacedo/python-statemachine


public class CoffeeMachineFSM
{
    public CoffeeMachineState State => _machine.State;
    
    private StateMachine<CoffeeMachineState, CoffeeMachineTrigger> _machine;

    public string ToMermaidGraph() => MermaidGraph.Format(_machine.GetInfo());
    
    public CoffeeMachineFSM()
    {
        _machine = new StateMachine<CoffeeMachineState, CoffeeMachineTrigger>(CoffeeMachineState.Off);

        _machine.Configure(CoffeeMachineState.Off)
            .Permit(CoffeeMachineTrigger.TurnOn, CoffeeMachineState.Ready)
            // .Ignore(CoffeeMachineTrigger.TurnOff)
            .Permit(CoffeeMachineTrigger.Fail, CoffeeMachineState.Broken);

        _machine.Configure(CoffeeMachineState.Ready)
            .Permit(CoffeeMachineTrigger.TurnOff, CoffeeMachineState.Off)
            .Permit(CoffeeMachineTrigger.Fail, CoffeeMachineState.Broken);

        _machine.Configure(CoffeeMachineState.Broken)
            .Permit(CoffeeMachineTrigger.Repair, CoffeeMachineState.Off);
    }

    public void TurnOn()
    {
        _machine.Fire(CoffeeMachineTrigger.TurnOn);
    }

    public void TurnOff()
    {
        _machine.Fire(CoffeeMachineTrigger.TurnOff);
    }

    public void Fail()
    {
        _machine.Fire(CoffeeMachineTrigger.Fail);
    }

    public void Repair()
    {
        _machine.Fire(CoffeeMachineTrigger.Repair);
    }

}