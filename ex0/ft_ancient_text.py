#!/usr/bin/env python3

import sys
import typing


def read_file(fichier: str) -> None:
    # en gros le type de mon file est soit typing.IO[str] soit None
    # dans les deux cas je les initialise à None d'où le = None
    # tant que je n'ai pas open ce sera None sont type
    file: typing.IO[str] | None = None
    try:
        # open(path, mode)
        # Quand tu appelles open(path, mode) en mode texte (comme "r" ou "w"),
        # Python ne renvoie pas « le fichier » ni une chaîne de caractères :
        # il renvoie un objet fichier (file object), plus précisément une
        # instance de io.TextIOWrapper (qui implémente l'interface de flux
        # texte, annotable avec typing.IO[str] ou io.TextIOBase).
        file = open(fichier, "r")
        print("---")
        print()
        print(file.read())
        print()
        print("---")
    except FileNotFoundError as e:
        print(f"Error opening file '{fichier}': {e}")
    except PermissionError as e:
        print(f"Error opening file '{fichier}: {e}")
    except IsADirectoryError as e:
        print(f"Error opening file '{fichier}: {e}")
    except UnicodeDecodeError as e:
        print(f"Error opening file '{fichier}: {e}")

    finally:
        if file is not None:
            print(f"File '{fichier}' closed.")
            file.close()


def main() -> None:
    if len(sys.argv) > 2:
        print("Usage: Only one argument <file> please")
    if len(sys.argv) == 1:
        print("Usage: ft_ancient_text.py <file>")
    if len(sys.argv) == 2:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{sys.argv[1]}'")
        read_file(sys.argv[1])


if __name__ == "__main__":
    main()
