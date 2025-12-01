# Lê 5 valores e mostra todos, o maior, o menor e a média
valores = [float(input(f"{i+1}º valor: ")) for i in range(5)]
print("Valores lidos:", valores)
print("Maior:", max(valores))
print("Menor:", min(valores))
print(f"Média: {sum(valores)/5:.2f}")