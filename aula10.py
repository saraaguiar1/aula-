# import datetime as date

# def calculadora_idade():
#     data_str = input("Digite sua data de nascimento (dd/mm/aaaa): ")
    
#     try:
#         nascimento = datetime.strptime(data_str, "%d/%m/%Y").date()
#         ano_atual = date.today().year
#         idade = ano_atual - nascimento.year
        
#         print(f"Você tem {idade} anos.")
        
#     except ValueError:
#         print("Data inválida. Por favor, use o formato dd/mm/aaaa.")

# if __name__ == "__main__":
#     from datetime import datetime
#     calculadora_idade()


# import datetime as date

# def sistema_emprestimo():
#     data_str = input("Digite a data de devolução do livro (dd/mm/aaaa): ")
    
#     try:
#         data_devolucao = datetime.strptime(data_str, "%d/%m/%Y").date()
#         hoje = date.today()
        
#         diferenca = (data_devolucao - hoje).days
        
#         if diferenca > 0:
#             print(f"Você tem {diferenca} dias para devolver.")
#         elif diferenca < 0:
#             print(f"O livro está atrasado em {-diferenca} dias!")
#         else:
#             print("O livro vence hoje!")
            
#     except ValueError:
#         print("Data inválida. Por favor, use o formato dd/mm/aaaa.")

# if __name__ == "__main__":
#     sistema_emprestimo()
    