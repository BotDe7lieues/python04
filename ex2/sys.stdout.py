import sys

sys.stdout.write("Nom du fichier svp : ")
sys.stdout.flush()
line = sys.stdin.readline().rstrip("\n")
print(repr(line))
print(line)