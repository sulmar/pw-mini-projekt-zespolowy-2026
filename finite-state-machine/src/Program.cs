var coffeeMachine = new CoffeeMachineFSM();

Console.ForegroundColor = ConsoleColor.DarkGreen;
Console.WriteLine(coffeeMachine.ToMermaidGraph());
Console.ResetColor();

Console.WriteLine(coffeeMachine.State); // Off

coffeeMachine.TurnOff();
coffeeMachine.TurnOff();

coffeeMachine.TurnOn();
Console.WriteLine(coffeeMachine.State); // Ready

coffeeMachine.Fail();
Console.WriteLine(coffeeMachine.State); // Broken

coffeeMachine.Repair();
Console.WriteLine(coffeeMachine.State); // Off

coffeeMachine.TurnOn();
Console.WriteLine(coffeeMachine.State); // Ready
