import csv

def print_graphic_designers(filename):
    print("GRAPHIC DESIGNERS")
    print("=================")
    
    try:
        with open(filename, mode='r', newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            
            for row in reader:
                if row['Job Title'] == 'Graphic Designer':
                    print(f"{row['First Name']} {row['Last Name']},{row['Email']}")
                    
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except KeyError as e:
        print(f"Error: The column {e} was not found in the CSV file. Please check the headers.")

if __name__ == "__main__":
    print_graphic_designers('it_company.csv')