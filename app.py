import random

def jogo_adivinhação():
   numero_secreto = random.randint(1,100)
   tentativas = 0

   print ("jogo do palpite tente adivinhar")
   print("de seu palpite de um número de 1 a 100")

   while True:
        palpite = int(input("fale seu palpite:"))
        tentativas += 1 

        if palpite < numero_secreto:
            print("O numero é maior.")
        elif palpite > numero_secreto:
            print ("O numero  é menor.")
        else:
            print(f"Você acertou o numero!!!!!!!! {numero_secreto}!")
            print(f"Total de tentativas: {tentativas}!")
            break

jogo_adivinhação()  
