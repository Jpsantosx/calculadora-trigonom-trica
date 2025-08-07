from os import system
from time import sleep
import math
while True:
    system("cls")

    print("-"*50)
    print(" "* 15, "Calculadora Trigonômetrica")
    print("-"* 50)
    print("opções funções")
    print(" 1   -  Seno de um ângulo   ")
    print(" 2   - Cosseno de um ângulo   ")
    print(" 3   -  Tangente de um ângulo    ")
    print(" 4   -  SAIR DO SISTEMA   ")
    print("-"*50)

    try:
        opcao=int(input("Escolha uma opção:"))
        if opcao ==1:
            nume1= float(input("Informe o cateto oposto:"))
            nume2= float(input("Informe a hipotenusa:"))
            resultado= math.sin(nume1/nume2)
            print(f"O seno do ângulo é:{resultado}")
        elif opcao ==2:
            nume1= float(input("Informe o cateto adjacente:"))
            nume2= float(input("Informe a hipotenusa:"))
            resultado= math.cos(nume1/nume2)
            print(f"O cosseno do ângulo é:{resultado}")
            
        elif opcao ==4:
            nume1= float(input("Informe o cateto oposto:"))
            nume2= float(input("Informe o cateto adjacente:"))
            resultado= math.tan(nume1/nume2)
            print(f"A tangente do ângulo é{resultado}")
       
        elif opcao ==4:
            print("opção sair!")
            sleep(1)
            break
        else:
            print("ERRO")
    except ValueError:
        print("valor errado.Digite somente numeros.")
    finally:
        input("Precione para continuar...")