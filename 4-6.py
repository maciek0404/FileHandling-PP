def count_file_stats(filename):
    num_lines = 0
    num_chars = 0
    num_words = 0
    try:
        with open(filename, encoding="utf-8") as f:
            for line in f:
                num_lines += 1
                num_chars += len(line)
                words = line.split()
                num_words += len(words)
    except FileNotFoundError:
        print(f"Error: plik '{filename}' nie istnieje.")
        return
    except Exception as e:
        print(f"Wystąpił błąd podczas czytania pliku: {e}")
        return

    print(f"File name: {filename}")
    print(f"Number of lines: {num_lines}")
    print(f"Number of characters: {num_chars}")
    print(f"Number of words: {num_words}")


if __name__ == "__main__":
    fname = input("Enter file name: ")
    count_file_stats(fname)