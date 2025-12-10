file_name = 'it_company.csv'

try:
    with open(file_name, 'r', encoding='utf-8') as file:
        
        for i, line in enumerate(file, 1):
            
            print(line, end='')
            
            if i % 5 == 0:
                input("Naciśnij klawisz Enter...")
                
except FileNotFoundError:
    print(f"Błąd: Plik '{file_name}' nie został znaleziony.")