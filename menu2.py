from colorama import Fore, Style, init
init()
import random

while True:
    print(Fore.RED + "==============================")
    print("   OUTTASIGHT")
    print("   HACKER ÉTICO - LUANDA")
    print("==============================" + Style.RESET_ALL)
    print("1 - Ver o meu Banner")
    print("2 - Jogo Hackeia o Código")
    print("3 - Verificador de Password V2")
    print("4 - Sair")
    escolha = input("Escolhe (1-4): ")
    if escolha == "1":
        print(Fore.RED + "OUTTASIGHT ESTÁ ONLINE!" + Style.RESET_ALL)
    elif escolha == "2":
        numero = random.randint(1, 100)
        tent = 0
        while True:
            palpite = int(input("Teu palpite: "))
            tent = tent + 1
            if palpite == numero:
                print(Fore.RED + f"ACERTASTE em {tent} tentativas!" + Style.RESET_ALL)
                break
            elif palpite < numero:
                print("MAIOR!")
            else:
                print("MENOR!")
    elif escolha == "3":
        senha = input("Escreve password: ")
        nota = 0
        if len(senha) >= 8:
            nota = nota + 25
            print("✅ Tem 8+ letras")
        else:
            print("❌ Muito curta")
        if any(c.isdigit() for c in senha):
            nota = nota + 25
            print("✅ Tem número")
        else:
            print("❌ Sem número")
        if any(c.isupper() for c in senha):
            nota = nota + 25
            print("✅ Tem MAIÚSCULA")
        else:
            print("❌ Sem MAIÚSCULA")
        if any(c in "!@#$%" for c in senha):
            nota = nota + 25
            print("✅ Tem símbolo!")
        else:
            print("❌ Sem símbolo")
        print(f"NOTA FINAL: {nota}/100")
    elif escolha == "4":
        print("Até já, Lendário!")
        break
