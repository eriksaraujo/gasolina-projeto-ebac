import pandas as pd
import matplotlib.pyplot as plt

# Carregar os dados
df = pd.read_csv("gasolina.csv")

# Criar o gráfico
plt.figure(figsize=(8,5))
plt.plot(df["dia"], df["venda"], marker="o", linestyle="--", color="green", label="Preço médio")

plt.title("Preço médio da gasolina - Julho/2021 (SP)")
plt.xlabel("Dia")
plt.ylabel("Preço (R$)")
plt.legend()
plt.grid(True)

# Salvar o gráfico
plt.savefig("gasolina.png")
plt.show()
