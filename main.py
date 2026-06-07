#Criação classe
class Robo:
    def __init__(self, nome):
        self.nome = nome
        self.bateria = 100
        self.ligado = False

    def ligar(self):
        if self.ligado == True:
            print("⚠️ O robô já está ligado!")
        elif self.bateria > 0:
            self.ligado = True
            print("🤖 Bip bop! O robô", self.nome, "está ligado!")
        else:
            print("❌ Sem bateria!")

    def trabalhar(self):
        if self.ligado == False:
            print("⚠️ Ligue o robô primeiro!")
        elif self.bateria < 20:
            print("❌ Bateria insuficiente!")
        else:
            self.bateria -= 20
            print("⚙️ Trabalhando...")
            print("🔋 Bateria restante:", self.bateria)

    def desligar(self):
        if self.ligado == False:
            print("⚠️ O robô já está desligado!")
        else:
            self.ligado = False
            print("🔌 Robô desligado!")


# Programa
print("=================================")
print("  🤖     CRIADOR DE ROBÔ      🤖  ")
print("=================================")

nome = input("Digite o nome do seu robô: ")
robo = Robo(nome)

opcao = 0

while opcao != 5:
    print("=============================")
    print("🤖 Robô:", robo.nome)
    print("🔋 Bateria:", robo.bateria)

#Status - ligado vs desligado 
    if robo.ligado:
        print("🔌 Status: 🟢 Ligado")
    else:
        print("🔌 Status: 🔴 Desligado")

    print("==============================")
    print("1 - Ligar")
    print("2 - Trabalhar")
    print("3 - Desligar")
    print("4 - Status")
    print("5 - Sair")

    opcao = int(input("Escolha uma opção: "))

#escolha de atividades do rôbo 
    if opcao == 1:
        robo.ligar()
    elif opcao == 2:
        robo.trabalhar()
    elif opcao == 3:
        robo.desligar()
    elif opcao == 4:
        print("📊 Status atualizado!")
    elif opcao == 5:
        print("Encerrando...")
    else:
        print("❌ Opção inválida!")
