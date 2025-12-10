import csv

with open('clothing.csv', mode='r', newline='', encoding='utf-8') as csvfile:
    # DictReader automatycznie traktuje pierwszy wiersz jako nagłówki
    reader = csv.DictReader(csvfile)

    print("Produkty spełniające kryteria (Cena < 60 i Stan < 40):")
    print("-" * 50)

    for row in reader:
        price = float(row['Price'])
        stock = int(row['Stock_Quantity'])
        
        if price < 60 and stock < 40:
            print(f"Produkt: {row['Product_Name']}, Rozmiar: {row['Size']}, Cena: {price}, Ilość: {stock}")