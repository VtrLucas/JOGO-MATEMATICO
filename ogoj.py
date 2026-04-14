import random
x=random.randint(1,10)
y=random.randint(1,10)
sinais=["+", "-", "*", "/"]
sinal_operador = random.choice(sinais)
resultado=x,sinal_operador,y
print(x,sinal_operador,y)
print(resultado)
if (sinal_operador == "+") :
  resultado = x + y
 # print(resultado)
elif(sinal_operador == "-"):
  resultado = x - y
 # print(resultado)
elif(sinal_operador == "*"):
  resultado= x*y
  #print(resultado)
elif(sinal_operador == "/"):
  resultado= x/y
 # print(resultado)
else :
  print("não definido")
resposta=float(input("digite o a resposta:"))
verificador_resposta= resultado==resposta
print(f"qual a resposta: {verificador_resposta}")
print(f"a resposta e:{resultado}")