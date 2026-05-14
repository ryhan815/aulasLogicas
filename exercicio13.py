peso = float(input("digite seu peso (kg):"))
altura = float(input("digite sua altura (m):"))
                     
imc = peso / altura **2

if imc < 18.5: 
    print("classificação magreza")
elif imc < 25:
    print("classificação: normal")
elif imc < 30:
    print("obeso")
    