#!/usr/bin/env python3

import argparse
from io import StringIO
from Bio import Phylo

def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("-t", help="drzewo przekazane jako argument")
    parser.add_argument("-f", help="drzewo wczytane z pliku zawierającego jedno drzewo")

    parser.add_argument("-w", action="store_true", help="parsowanie drzewa własną funkcją")
    parser.add_argument("-b", action="store_true", help="parsowanie drzewa z Biopythonem")

    parser.add_argument("--output", help="zapisuje drzewo do wskazanego pliku")

    parser.add_argument("-o", help="stara etykieta liścia")
    parser.add_argument("-n", help="nowa etykieta liścia")

    args = parser.parse_args()

    # 1. Wczytywanie danych
    if args.t and args.f:
        print("Przekaż tylko jedno drzewo: -t lub -f")
        exit()

    if not args.t and not args.f:
        print("Należy podać -t lub -f")
        exit()

    # 2. Parsowanie drzewa
    if not args.w and not args.b:
        print("Należy podać sposób parsowania drzewa: -w lub -b")
        exit()

    if args.w and args.b:
        print("Wybierz tylko jeden sposób parsowania: -w lub -b")
        exit()    
        
    # 4. Zmiana etykiety liścia
    if args.o and not args.n:
        print("Podaj również -n")
        exit()

    if args.n and not args.o:
        print("Podaj również -o")
        exit()

    return args

# 1. Wczytywanie danych
def read_tree(args):
    if args.t:
        return args.t

    if args.f:
        file = open(args.f, "r")
        tree = file.read().strip()
        file.close()
        return tree

#2. parsowanie drzewa

# a)własny parser
def parse_custom(newick_str):
    text = newick_str.strip().replace(";", "")
    parts = text.replace("(", "(,").replace(")", ",)").split(",")
    tree = []
    stack = [tree]

    for part in parts:
        name = part.strip()

        if name == "(":
            branch = []
            stack[-1].append(branch)
            stack.append(branch)

        elif name == ")":
            stack.pop()

        elif name:
            stack[-1].append(name)

    return tree[0]

# b)gotowa implementacja
def parse_biopython(newick_str):
    with open("temp_tree.nwk", "w") as plik:
        plik.write(newick_str)
    return Phylo.read("temp_tree.nwk", "newick")
    
#3. zapis drzewa
def save_tree(tree, output_path=None):
    # for parse_custom
    if isinstance(tree, list):
        newick = str(tree).replace("[", "(").replace("]", ")").replace("'", "") + ";"
        tree = Phylo.read(StringIO(newick), "newick")

    # for parse_biopython
    if output_path:
        Phylo.write(tree, output_path, "newick")
    else:
        Phylo.draw_ascii(tree)

# 4. Zmiana etykiety liścia
def change_label(tree, old_label, new_label):
    # z Biopythonem
    if not isinstance(tree, list):
        for leaf in tree.get_terminals():
            if leaf.name == old_label:
                leaf.name = new_label
                return True

    # z własnym parserem
    else:
        for i in range(len(tree)):
            if isinstance(tree[i], list):
                if change_label(tree[i], old_label, new_label):
                    return True

            elif tree[i] == old_label:
                tree[i] = new_label
                return True

    return False
            

def main():
    args = parse_args()
    newick_str = read_tree(args)

    # 2. Wybór parsera
    if args.w:
        tree = parse_custom(newick_str)
    else:
        tree = parse_biopython(newick_str)

    # 3. Zmiana etykiety liścia
    if args.o and args.n:
        if not change_label(tree, args.o, args.n):
            print("Nie znaleziono liścia", args.o)

    # 4. Wyświetlenie lub zapis drzewa
    save_tree(tree, args.output)

if __name__ == "__main__":
    main()