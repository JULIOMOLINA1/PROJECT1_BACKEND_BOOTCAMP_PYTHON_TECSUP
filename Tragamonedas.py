import random

# machines = {}


class Tragamonedas:
    def __init__(
        self,
        name,
        credits=0,
        symbols=None,
        jugadasGanadoras=0,
        jugadasPerdedoras=0,
        jackpots=0,
        premiosChicos=0,
    ):
        self.name = name
        self._credits = credits
        if symbols is None:
            self.symbols = []
        else:
            self.symbols = symbols
        self.jugadasGanadoras = jugadasGanadoras
        self.jugadasPerdedoras = jugadasPerdedoras
        self.jackpots = jackpots
        self.premiosChicos = premiosChicos
        #   machines[name] = credits

    def setCredits(self, newCredits):
        self._credits = newCredits

    def getCredits(self):
        return self._credits

    def mostrar(self):
        return f"🎰 {self.name} con {self.getCredits()} creditos"

    def girar(self):
        simbolos = self.symbols
        randomSymbols = []
        for number in range(0, 3):
            randomSymbols.append(simbolos[random.randint(0, len(simbolos) - 1)])
        return randomSymbols

    def jugar(self, apuesta):
        if self.getCredits() > 0:
            if self.getCredits() >= apuesta:
                self.setCredits(self.getCredits() - apuesta)
                resultadoGirar = self.girar()
                print(resultadoGirar)
                if resultadoGirar[0] == resultadoGirar[1] == resultadoGirar[2]:
                    self.jugadasGanadoras += 1
                    self.jackpots += 1
                    self.setCredits(self.getCredits() + apuesta * 10)
                    print(f"Ganaste un jackpot de {apuesta*10} creditos.")
                elif (
                    resultadoGirar[0] == resultadoGirar[1]
                    or resultadoGirar[1] == resultadoGirar[2]
                    or resultadoGirar[0] == resultadoGirar[2]
                ):
                    self.jugadasGanadoras += 1
                    self.premiosChicos += 1
                    self.setCredits(self.getCredits() + apuesta * 2)
                    print(f"Ganaste un premio chico de {apuesta*2} creditos.")
                else:
                    self.jugadasPerdedoras += 1
                    print(f"Perdiste {apuesta} creditos.")
            else:
                print(
                    f"Solo tienes {self.getCredits()} creditos para jugar . Menora tu apuesta"
                )
        else:
            print("Esta maquina no tiene creditos.")

    def showStatistics(self):
        print(f"En la maquina {self.name} obtuviste: ")
        print(f"{self.jugadasGanadoras} jugadas ganadoras.")
        print(f"{self.jugadasPerdedoras} jugadas donde perdiste.")
        print(f"{self.jackpots} jackpots de premio. ")
        print(f"{self.premiosChicos} premios chicos.")


machine1 = Tragamonedas("Los frutales", 350, ["🍒", "🍎", "🍇", "🍉", "🥭", "🍐"])
machine2 = Tragamonedas("Animales", 200, ["🐒", "🐕", "🐺", "🦊", "🐱", "🦍"])


class TragamonedasJulio(Tragamonedas):
    def jugar(self, apuesta):
        if self.getCredits() > 0:
            if self.getCredits() >= apuesta:
                self.setCredits(self.getCredits() - apuesta)
                resultadoGirar = self.girar()
                print(resultadoGirar)
                if "😇" in resultadoGirar:
                    self.setCredits(self.getCredits() + 100)
                    print("Te toco 😇 ganaste 100 creditos extra.")
                if resultadoGirar[0] == resultadoGirar[1] == resultadoGirar[2]:
                    self.jugadasGanadoras += 1
                    self.jackpots += 1
                    self.setCredits(self.getCredits() + apuesta * 15)
                    print(f"Ganaste un jackpot de {apuesta*15} creditos.")
                elif (
                    resultadoGirar[0] == resultadoGirar[1]
                    or resultadoGirar[1] == resultadoGirar[2]
                    or resultadoGirar[0] == resultadoGirar[2]
                ):
                    self.jugadasGanadoras += 1
                    self.premiosChicos += 1
                    self.setCredits(self.getCredits() + apuesta * 2)
                    print(f"Ganaste un premio chico de {apuesta*2} creditos.")
                else:
                    self.jugadasPerdedoras += 1
                    print(f"Perdiste {apuesta} creditos.")
            else:
                print(
                    f"Solo tienes {self.getCredits()} creditos para jugar . Menora tu apuesta"
                )
        else:
            print("Esta maquina no tiene creditos.")


machine3 = TragamonedasJulio("Emojis", 400, ["😀", "😇", "🤣", "😎", "🤔", "😐"])


def playMachine(machineN):
    while True:
        print(f"Tienes {machineN.getCredits()} creditos para jugar.")
        if machineN.getCredits() == 0:
            break
        print(f"¿Cuanto quieres apostar? ")
        try:
            apostarNumber = int(input("Ingresa la cantidad:"))
            if apostarNumber == 0:
                break
            machineN.jugar(apostarNumber)
        except ValueError:
            print("Error, no se ingreso un numero.")


while True:
    print("Bienvenido. ")
    print("Elige la opcion que desees:")
    print(f"1. {machine1.mostrar()}")
    print(f"2. {machine2.mostrar()}")
    print(f"3. {machine3.mostrar()}")
    print("4. Mostrar estadisticas.")
    print("5. Salir")
    try:
        option = int(input("Ingresa el numero: "))
        if option != 5:
            if option == 1:
                playMachine(machine1)
            elif option == 2:
                playMachine(machine2)
            elif option == 3:
                playMachine(machine3)
            elif option == 4:
                machine1.showStatistics()
                machine2.showStatistics()
                machine3.showStatistics()
            else:
                print("Opcion invalida, intente de nuevo.")
        else:
            print("Gracias por su visita.")
            print(
                f"La maquina {machine1.name} se quedo con {machine1.getCredits()} creditos."
            )
            print(
                f"La maquina {machine2.name} se quedo con {machine2.getCredits()} creditos."
            )
            print(
                f"La maquina {machine3.name} se quedo con {machine3.getCredits()} creditos."
            )
            break
    except ValueError:
        print("Error, no se ingreso un numero.")
