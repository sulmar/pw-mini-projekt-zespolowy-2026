# CoffeeMachineDemo

Prosty projekt konsolowy (.NET 10) demonstrujący model automatu do kawy jako maszyny stanów.

## Stany automatu

Automat do kawy może znajdować się w jednym z trzech stanów (`CoffeeMachineState`):

- **Off** (wyłączony) – stan początkowy automatu.
- **Ready** (gotowy) – automat jest włączony i gotowy do pracy.
- **Broken** (uszkodzony) – automat uległ awarii i wymaga naprawy.

## Operacje

| Metoda      | Dozwolony stan początkowy | Stan po operacji | Zachowanie w innych stanach                        |
|-------------|---------------------------|------------------|----------------------------------------------------|
| `TurnOn()`  | Off                       | Ready            | Wyjątek `InvalidOperationException`                |
| `TurnOff()` | Ready                     | Off              | Off: brak zmiany stanu; Broken: wyjątek            |
| `Fail()`    | Off, Ready                | Broken           | Broken: wyjątek `InvalidOperationException`        |
| `Repair()`  | Broken                    | Off              | Off/Ready: wyjątek `InvalidOperationException`     |

## Zasady działania

1. Początkowo automat jest wyłączony (Off).
2. Włączenie automatu (`TurnOn`) powoduje przejście ze stanu Off do stanu Ready.
3. Wyłączenie automatu (`TurnOff`) powoduje przejście ze stanu Ready do stanu Off.
4. Próba wyłączenia już wyłączonego automatu (`TurnOff`) nie powoduje zmiany jego stanu.
5. Awaria (`Fail`) może wystąpić zarówno w stanie Off, jak i Ready. W obu przypadkach automat przechodzi do stanu Broken.
6. Naprawa automatu (`Repair`) powoduje przejście ze stanu Broken do stanu Off.
7. Po naprawie automat wymaga ponownego włączenia, aby był gotowy do pracy.

## Diagram

```mermaid
stateDiagram-v2
        Off --> Ready : TurnOn
        Off --> Broken : Fail
        Off --> Off : TurnOff
        Ready --> Off : TurnOff
        Ready --> Broken : Fail
        Broken --> Off : Repair
[*] --> Off
```



## Diagram przejść

```
  Off --TurnOn()--> Ready
  Off <--TurnOff()-- Ready
  Off --Fail()--> Broken
  Ready --Fail()--> Broken
  Broken --Repair()--> Off
```

Uwaga: `TurnOff()` w stanie Off nic nie robi (pętla bez zmiany stanu).

## Uruchomienie

Z katalogu projektu (`finite-state-machine/src`):

```bash
dotnet run
```

Oczekiwany wynik:

```
Off
Ready
Broken
Off
Ready
```

## Struktura projektu

- `CoffeeMachineDemo.csproj` – plik projektu (.NET 10).
- `CoffeeMachine.cs` – enum `CoffeeMachineState` oraz klasa `CoffeeMachine` z logiką przejść stanów.
- `Program.cs` – przykład użycia: włączenie, awaria, naprawa i ponowne włączenie automatu.
