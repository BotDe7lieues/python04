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
        content = file.read()
        print("---")
        print(content)
        print("---")
    except FileNotFoundError as e:
        print(f"[STDERR] Error opening file '{fichier}': {e}", file=sys.stderr)
    except PermissionError as e:
        print(f"[STDERR] Error opening file '{fichier}': {e}", file=sys.stderr)
    except IsADirectoryError as e:
        print(f"[STDERR] Error opening file '{fichier}': {e}", file=sys.stderr)
    except UnicodeDecodeError as e:
        print(f"[STDERR] Error opening file '{fichier}': {e}", file=sys.stderr)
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
        sys.stdout.write("Enter new file name (or empty): ")
        # flush force l'envoi, dans un terminal la sortie est souvent
        # line-buffered(vidée après chaque \n ou quand le prog attend
        # sur stdin. Mais si la sortie est redirigée vers un fichier
        # ou un pipe, un texte sans \n peut rester coincé dans le tampon)
        sys.stdout.flush()
        # quand je presse enter dans le terminal ça me le garde
        # dans le nom de fichier donc je dois .rstrip
        # le \r c'est pour carriage return, ramène le curseur au début de la
        # ligne actuelle sans forcément descendre (souvent sur windows pas mac)
        new_name = sys.stdin.readline().rstrip("\r\n")
        if new_name:
            try:
                out_file: typing.IO[str] | None = None
                # avec "w" si le fichier n'existe pas encore, open le crée,
                # s'il existe déjà il le vide pour partir de zéro
                # si je tente new_name pointe vers un dossier
                # ça raise une erreur IsADirectoryError
                out_file = open(new_name, "w")
                out_file.write(new_text)
                print(f"Saving data to '{new_name}'")
                print(f"Data saved in file '{new_name}'.")
            except OSError as e:
                print(f"[STDERR] Error creating new file: {e}",
                      file=sys.stderr)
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
