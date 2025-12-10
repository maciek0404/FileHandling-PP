import re
file_name = 'files.txt'
try:
    with open(file_name, 'r') as file:
        for line in file:
            name = line.strip()
            if name.endswith('.html'):
                print(name)

except FileNotFoundError:
    print(f"Plik '{file_name}' nie istnieje.")

except Exception as e:
    print(f"Wystąpił błąd: {e}")
    





    
