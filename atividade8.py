nascimento = int(input("Escreva o ano do seu nascimento: "))
anoatual = int(input("Escreva o ano atual: "))

idadeano = anoatual - nascimento
idademeses = idadeano * 12
idadedias = idademeses * 30
idadesemanas = idademeses * 7

print(f"Sua idade em anos é {idadeano} \n"
      f"Sua idade em meses é {idademeses} \n"
      f"Sua idade em dias é {idadedias} \n"
      f"Sua idade em semanas é {idadesemanas}")