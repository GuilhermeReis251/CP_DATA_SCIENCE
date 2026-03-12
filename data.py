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





filmes["vote_average"] = pd.to_numeric(filmes["vote_average"], errors="coerce")
filmes["vote_count"] = pd.to_numeric(filmes["vote_count"], errors="coerce")


print("Correlação nota média x número de votos:", filmes["vote_average"].corr(filmes["vote_count"]))


plt.scatter(filmes["vote_average"], filmes["vote_count"])
plt.xlabel("Nota média")
plt.ylabel("Número de votos")
plt.title("Relação entre nota média e número de votos")
plt.show()







Q1 = filmes["revenue"].quantile(0.25)
Q3 = filmes["revenue"].quantile(0.75)

IQR = Q3 - Q1

limite_inferior = Q1 - 1.5 * IQR
limite_superior = Q3 + 1.5 * IQR

plt.boxplot(filmes["revenue"])
plt.title("Boxplot da receita (antes de remover outliers)")
plt.ylabel("Receita")
plt.show()

filmes_sem_outliers = filmes[
    (filmes["revenue"] >= limite_inferior) &
    (filmes["revenue"] <= limite_superior)
]

plt.boxplot(filmes_sem_outliers["revenue"])
plt.title("Boxplot da receita (depois de remover outliers)")
plt.ylabel("Receita")
plt.show()