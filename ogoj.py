from ast import Break
import random

vida_total=3
while vida_total>0:
  x=random.randint(1,10)
  y=random.randint(1,10)
  sinais=["+", "-", "*", "/"]
  sinal_operador = random.choice(sinais)

  dano=1
  resultado=x,sinal_operador,y

  print(x,sinal_operador,y)

  if (sinal_operador == "+") :
    resultado = x + y
  elif(sinal_operador == "-"):
    resultado = x - y
  elif(sinal_operador == "*"):
    resultado= x*y
  elif(sinal_operador == "/"):
    resultado= x/y
  else :
    print("não definido")
  print("quantidade de vida",vida_total)
  resposta=float(input("digite o a resposta:"))
  verificador_resposta= resultado==resposta
  if verificador_resposta==True:
    print("acertou")
  else:
    print("errou")
    vida_total=vida_total-dano
    print("quantidade de vidas",vida_total)
if(vida_total==0):
  print("Suas vidas foram zeradas,então VOCÊ PERDEU")
  Break
