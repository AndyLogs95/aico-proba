def salut(nume):
    if not isinstance(nume, str) or not nume.strip():
        raise ValueError("Numele nu poate fi gol")
    return f"Salut, {nume}!"
