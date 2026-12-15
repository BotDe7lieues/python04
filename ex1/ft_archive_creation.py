#!/usr/bin/env python3

import sys
import typing


def cut_and_write(fichier: str) -> str:
    part = fichier.splitlines()
    new_text: list[str] = []
    for x in part:
        new_text.append(x + '#')
    modified_text = "\n".join(new_text)
    return modified_text


def read_file(fichier: str) -> None:
    # en gros le type de mon file est soit typing.IO[str] soit None
    # dans les deux cas je les initialise à None d'où le = None
    # tant que je n'ai pas open ce sera None sont type
    file: typing.IO[str] | None = None
    content: str | None = None
    try:
        # open(file, mode), avec "r" le fichier doit déjà exister
        file = open(fichier, "r")
        # ensuite le file.read devient read_file, une str
        content = file.read()
        print("---")
        print(content)
        print("---")
    except FileNotFoundError as e:
        print(f"Error opening file '{fichier}': {e}")
    except PermissionError as e:
        print(f"Error opening file '{fichier}': {e}")
    except IsADirectoryError as e:
        print(f"Error opening file '{fichier}': {e}")
    except UnicodeDecodeError as e:
        print(f"Error opening file '{fichier}': {e}")
    finally:
        if file is not None:
            print(f"File '{fichier}' closed.")
            file.close()
    # si la lecture a échoué content reste None
    # avec ce if ont évite de transformer ou enregistrer des données inex
    if content is not None:
        print()
        print("Transform data:")
        new_text = cut_and_write(content)
        print("---")
        print(new_text)
        print("---")
        new_name = input("Enter new file name (or empty): ")
        if new_name:
            try:
                out_file: typing.IO[str] | None = None
                # avec "w" si le fichier n'existe pas encore, open le crée,
                # s'il existe déjà il le vide pour partir de zéro
                # si je tente new_name pointe vers un dossier
                # ça raise une erreur IsADirectoryError
                # ps: out_file est un objet I/O (input/output) (un flux)
                out_file = open(new_name, "w")
                out_file.write(new_text)
                print(f"Saving data to '{new_name}'")
                print(f"Data saved in file '{new_name}'.")
            except OSError as e:
                print(f"Error creating new file: {e}")
            finally:
                if out_file is not None:
                    out_file.close()
        else:
            print("Not saving data.")


def main() -> None:
    if len(sys.argv) > 2:
        print("Usage: Only one argument <file> please")
    if len(sys.argv) == 1:
        print("Usage: ft_ancient_text.py <file>")
    if len(sys.argv) == 2:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file '{sys.argv[1]}'")
        read_file(sys.argv[1])


if __name__ == "__main__":
    main()
