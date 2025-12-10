import re
def policz_samogloski(text):
    a = r'[aeiouyąęó]'
    find = re.findall(a,text,re.IGNORECASE)
    return len(find)

a = input('Wpisz tekst: ')
print(f'Liczba samogłosek w tekscie: {policz_samogloski(a)}')




