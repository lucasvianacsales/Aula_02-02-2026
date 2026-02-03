import pandas as pd

dados = pd.read_excel("boletins.xlsx", engine = "openpyxl")

# print(dados)


# Forma fundamental
# dados.loc[dados["nota_b1"].isnull(), "nota_b1"] = 0
# dados.loc[dados["nota_b2"].isnull(), "nota_b2"] = 0
# dados.loc[dados["nota_b3"].isnull(), "nota_b3"] = 0
# dados.loc[dados["nota_b4"].isnull(), "nota_b4"] = 0

# print(dados)


# Forma funcional
dados[["nota_b1", "nota_b2", "nota_b3", "nota_b4"]] = dados[["nota_b1", "nota_b2", "nota_b3", "nota_b4"]].fillna(0)


# Forma manual
# dados["media"] = (dados["nota_b1"] + dados["nota_b2"] + dados["nota_b3"] + dados["nota_b4"])/4


# Forma funcional
dados["media"] = dados[["nota_b1", "nota_b2", "nota_b3", "nota_b4"]].mean(axis=1)


dados["identificador"] = dados["nome"] + " / " + dados["turma"]


dados.loc[dados["media"]>7, "situacao"] = "APR"
dados.loc[(dados["media"]>=4) & (dados["media"]<7), "situacao"] = "REC"
dados.loc[dados["media"]<4, "situacao"] = "REP"

print(dados[dados["situacao"]=="APR"].sort_values("media", ascending=False)[["identificador", "media", "situacao"]])

print(dados[dados["situacao"]=="REC"].sort_values("media", ascending=False)[["identificador", "media", "situacao"]])

print(dados[dados["situacao"]=="REP"].sort_values("media", ascending=False)[["identificador", "media", "situacao"]])

print(dados)