import re

def nadawca_e_maila(text):
    match = re.search(r"^From:\s*(.+)", text, re.MULTILINE)
    return match.group(1).strip() if match else None

def odbiorca_e_maila(text):
    match = re.search(r"^To:\s*(.+)", text, re.MULTILINE)
    return match.group(1).strip() if match else None

def email_subject(text):
    match = re.search(r"^Subject:\s*(.+)", text, re.MULTILINE)
    return match.group(1).strip() if match else None

def email_body(text):
    match = re.search(r"\r?\n\r?\n(.*)", text, re.DOTALL)
    return match.group(1).strip() if match else None
