import csv

def get_genre_filename(genre):
    genre_map = {
        "Fantasy": "books_fantasy.txt",
        "Historical": "books_historical.txt",
        "Romance": "books_romance.txt",
        "Classic": "books_classic.txt"
    }
    return genre_map.get(genre, None)


def save_book(row, filename):
    with open(filename, "a", encoding="utf-8") as f:
        f.write(", ".join(row) + "\n")


def process_books(csv_file):
    try:
        with open(csv_file, newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            header = next(reader)

            try:
                genre_index = header.index("Genre")
            except ValueError:
                print("Brak kolumny 'Genre' w pliku!")
                return

            for row in reader:
                genre = row[genre_index]
                out_file = get_genre_filename(genre)

                if out_file:
                    save_book(row, out_file)
                else:
                    print(f"Nieznany gatunek: {genre}")

        print("Przetwarzanie zakończone.")

    except FileNotFoundError:
        print(f"Plik '{csv_file}' nie istnieje.")
    except Exception as e:
        print(f"Wystąpił błąd: {e}")


process_books("books.csv")