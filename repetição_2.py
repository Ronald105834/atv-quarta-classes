import os
os.system("cls")

lista_notas = []    

def calcular_media(lista_notas):
    resultado = sum(lista_notas) / 3
    return resultado

for i in range(3): 
    while True: 
        nota = float(input(f"Digite a nota: "))
        if 0 <= nota <= 10: 
            lista_notas.append(nota)
        else:
            print("Nota inválida ! Tente novamente...")