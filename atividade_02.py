import pandas as pd
#listas com categoria e quantidades totais de livros
categorias = ["literatura brasileira",
               "literatura estrangeira", "ciências", "matemática", "História"]

estoque = [12, 9, 18, 14, 20]

#Lista com a quantidade emprestada por categoria
emprestados = [4, 2, 7, 5, 6]


#Cconversão das listas em série
estoque_total = pd.Series(estoque, index=categorias)
emprestados_series = pd.Series(emprestados, index=categorias)

#Calculo dos livros disponíveis
disponiveis = estoque_total - emprestados_series
print(disponiveis)

#adição da nova categoria filosofica com valor ausente
estoque_total["filosofia"] = None
emprestados_series["filosofia"] = None
disponiveis["Filosofia"] = None

#filtrando categorias com mais de 5 livros disponiveis
mais_de_5_disponiveis = disponiveis[disponiveis > 5]

# Exibição dos dados filtrados
print("Categorias com mais de 5 livros disponíveis para empréstimos: ")
print(mais_de_5_disponiveis)