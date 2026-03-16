moeda1 = float(input("Quantas moedas de 1 centavo você tem? "))
moeda5 = float(input("Quantas moedas de 5 centavo você tem? "))
moeda10 = float(input("Quantas moedas de você 10 centavo tem? "))
moeda25 = float(input("Quantas moedas de você 25 centavo tem? "))
moeda50 = float(input("Quantas moedas de você 50 centavo tem? "))
moeda100 = float(input("Quantas moedas de você 1 real tem? "))

total = ((moeda1 * 1) + (moeda5 * 5) + (moeda10 * 10) + (moeda25 * 25) + (moeda50 * 50) + (moeda100 * 100)) / 100

print(f"O valor total em reais é {total} reais")