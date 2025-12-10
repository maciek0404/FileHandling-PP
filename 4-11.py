with open("potegi.txt", "w") as plik:
    for i in range(1, 101):
        druga = i ** 2
        trzecia = i ** 3
        linia = f"{i},{druga},{trzecia}"
        
        print(linia)       
        plik.write(linia + "\n")  





