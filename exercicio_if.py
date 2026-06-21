#Faça um programa que recebe do usuario duas notas de zero a dez 
#E escreva na tela Você esta aprovado Parabéns se a media da duas notas 
#For maior ou igual que sete. E você não foi aprovado se a media for menor que sete.
#Ainda usando o exemplo de media,acrecente uma terceira condição se a media for maior ou igual a cinco e menor que sete escreva na tela
print("----------------------")
print("-Verificador de Notas-")
print("----------------------")

nota1 = eval(input("Digite sua primeira nota:"))
nota2 = eval(input("Digite sua segunda nota: "))

media = (nota1 + nota2) / 2

if media >= 7:
    print("Você esta aprovado Parabéns!")
elif media >= 5 and media < 7:
    print("Você esta de recuperação.")
else:
    print("Você esta reprovado.")
