import random
x=random.randint(1,10)
y=random.randint(1,10)
sinais=["+", "-", "*", "/"]
sinal_operador = random.choice(sinais)
resultado=x,sinal_operador,y
print(resultado)
if (sinal_operador == "+") :
  soma = x + y
  print(soma)
elif(sinal_operador == "-"):
  subtracao = x - y
  print(subtracao)
elif(sinal_operador == "*"):
  multiplicacao= x*y
  print(multiplicacao)
elif(sinal_operador == "/"):
  divisao= x/y
  print(divisao)
else :
  print("não definido")