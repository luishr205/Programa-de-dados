pessoas = {
    1: {
        "nome": "Ana Silva",
        "idade": 28,
        "endereco": "Rua das Flores, 123, São Paulo",
        "ativo": True,
        "empresa": "TechNova"
    },
    2: {
        "nome": "Bruno Costa",
        "idade": 34,
        "endereco": "Avenida Brasil, 450, Rio de Janeiro",
        "ativo": False,
        "empresa": "GreenFoods"
    },
    3: {
        "nome": "Carla Mendes",
        "idade": 22,
        "endereco": "Praça da Liberdade, 78, Belo Horizonte",
        "ativo": True,
        "empresa": "DesignPlus"
    },
    4: {
        "nome": "Daniel Souza",
        "idade": 41,
        "endereco": "Travessa do Mercado, 12, Salvador",
        "ativo": True,
        "empresa": "LogiMax"
    },
    5: {
        "nome": "Eduarda Lima",
        "idade": 30,
        "endereco": "Rua dos Pinheiros, 204, Curitiba",
        "ativo": False,
        "empresa": "EducaPro"
    },
    6: {
        "nome": "Felipe ",
        "idade": 26,
        "endereco": "Alameda Santos, 300, Porto Alegre",
        "ativo": True,
        "empresa": "HealthBridge"
    },
    7: {
        "nome": "Gabriela ",
        "idade": 37,
        "endereco": "Rua Santa Catarina, 99, Florianópolis",
        "ativo": False,
        "empresa": "ArtLab"
    }
}

while True:
    print("\nDigite um número de 1 a 7 para ver os dados da pessoa:")
    for numero in pessoas:
        print(f"{numero}. {pessoas[numero]['nome']}")

    escolha_texto = input("Sua escolha (ou 'sair' para encerrar): ")
    if escolha_texto.strip().lower() == "sair":
        print("Encerrando a consulta. Até mais!")
        break

    try:
        escolha = int(escolha_texto)
    except ValueError:
        print("Entrada inválida. Digite um número de 1 a 7 ou 'sair'.")
        continue

    if escolha in pessoas:
        pessoa = pessoas[escolha]
        print("\nDados da pessoa selecionada:")
        print(f"Nome: {pessoa['nome']}")
        print(f"Idade: {pessoa['idade']}")
        print(f"Endereço: {pessoa['endereco']}")
        print(f"Ativo na empresa: {'Sim' if pessoa['ativo'] else 'Não'}")
        print(f"Empresa: {pessoa['empresa']}")
    else:
        print("Número fora do intervalo. Digite um valor de 1 a 7.")
        continue

    nova_consulta = input("\nDeseja consultar outra pessoa? (s/n): ")
    if nova_consulta.strip().lower() not in ["s", "sim"]:
        pessoa = pessoas[escolha]
