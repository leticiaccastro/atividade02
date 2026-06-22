# Solicita a cor do semáforo ao usuário
cor = input("Digite a cor do semáforo: ")

# Solicita se o usuário é pedestre ou motorista
tipo = input("Você é pedestre ou motorista? ")

# Verifica a cor informada e exibe a ação correspondente
if cor == "verde":
    print("Pode avançar com atenção.")

elif cor == "amarelo":
    print("Atenção! Prepare-se para parar.")

elif cor == "vermelho":
    # Condicional aninhada para o desafio extra
    if tipo == "pedestre":
        print("Você pode atravessar com atenção.")
    else:
        print("Pare! Aguarde o sinal verde.")

else:
    print("Cor inválida. Digite verde, amarelo ou vermelho.")