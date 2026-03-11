import pandas as pd
import matplotlib.pyplot as plt

filmes = pd.read_csv("movies.csv", engine="python", on_bad_lines="skip")

print(filmes.head())
print(filmes.info())
print((filmes.isnull().mean() * 100))
filmes = filmes.drop(columns=["homepage", "tagline"])


print("Média:", filmes["budget"].mean())
print("Mediana:", filmes["budget"].median())
print("Moda:", filmes["budget"].mode()[0])
print("Variância:", filmes["budget"].var())
print("Desvio padrão:", filmes["budget"].std())



print("Média:", filmes["revenue"].mean())
print("Mediana:", filmes["revenue"].median())
print("Moda:", filmes["revenue"].mode()[0])
print("Variância:", filmes["revenue"].var())
print("Desvio padrão:", filmes["revenue"].std())



plt.hist(filmes["budget"], bins="auto")
plt.title("Distribuição do orçamento dos filmes")
plt.xlabel("Orçamento")
plt.ylabel("Quantidade de filmes")
plt.show()

plt.hist(filmes["revenue"], bins="auto")
plt.title("Distribuição da receita dos filmes")
plt.xlabel("Receita")
plt.ylabel("Quantidade de filmes")
plt.show()




print("Correlação orçamento x receita:", filmes["budget"].corr(filmes["revenue"]))

plt.scatter(filmes["budget"], filmes["revenue"])
plt.xlabel("Orçamento")
plt.ylabel("Receita")
plt.title("Relação entre orçamento e receita dos filmes")
plt.show()