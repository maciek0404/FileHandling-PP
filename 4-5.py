import emails

def main():
    with open("email.txt", "r", encoding="utf-8") as f:
        text = f.read()

    print("Nadawca:", emails.nadawca_e_maila(text))
    print("Odbiorca:", emails.odbiorca_e_maila(text))
    print("Temat:", emails.email_subject(text))
    print("Treść wiadomości:\n", emails.email_body(text))

if __name__ == "__main__":
    main()
