def gerar_historico(historico):

    with open("historico.txt" , "w" , encoding="utf-8") as arquivo:

        for decisao in historico:

            arquivo.write(
                f"Conexao: {decisao['origem']} - {decisao['destino']} \n"
            )

            arquivo.write(
                f"Custo: {decisao['custo']} \n"
            )


            arquivo.write(
                f"Grupos independentes restantes: {decisao['grupos_restantes']}\n\n"
            )