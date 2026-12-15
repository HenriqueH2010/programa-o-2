numero = []
tamanho = 0
    
while tamanho < 5:
    print("Digite um número :")
    x = int(input())
    numero.append(x)
    tamanho = tamanho+1
         
print("Busque um valor: ")
a = int(input())

if a in numero:
    print("O valor está na lista")
    
else:
    print("O valor não está na lista")
    
print("Exclua o um valor")
    
print("Digite um número que você quer excluir da lista:")
b = int(input())
if b in numero:
    numero.remove(b)
    print(numero)
    
else:
    print("Esse número não está na lista:") 
    
print("Qual a posição valor você deseja retirar da lista?")
pos = int(input())

if pos in numero:
    valor = numero.pop(pos)
    print(valor)
    print(numero)
    
else:
    print("O valor não está ali")