n=float(input("digite a primeira nota"))
n2=float(input("digite a segunda nota"))
n3=float(input("digite a terceira nota"))
n4=float(input("digiye a quarta nota"))
media=(n+n2+n3+n4)/4
print(f'a media do aluno:{media:2f}')
if media>7.0:
    print("situação:aprovado")
elif media>=4.0:
    print("situacao de recuparação")
else:
    print("situação reprovado")
    