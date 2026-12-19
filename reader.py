#!/usr/bin/env python3

import argparse
from Bio import Phylo
from Bio.Phylo.BaseTree import Tree, Clade

def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("-t", help="drzewo przekazane jako argument")
    parser.add_argument("-f", help="drzewo wczytane z pliku zawierającego jedno drzewo")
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

    # 4. Zmiana etykiety liścia
    if args.o and not args.n:
        print("Podaj również -n")
        exit()

    if args.n and not args.o:
        print("Podaj również -o")
        exit()

    return args


def read_tree(args):
    if args.t:
        return args.t

    if args.f:
        file = open(args.f, "r")
        tree = file.read().strip()
        file.close()
        return tree

#!/usr/bin/env python3

import argparse
from Bio import Phylo
from Bio.Phylo.BaseTree import Tree, Clade

def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("-t", help="drzewo przekazane jako argument")
    parser.add_argument("-f", help="drzewo wczytane z pliku zawierającego jedno drzewo")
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
        

    # 4. Zmiana etykiety liścia
    if args.o and not args.n:
        print("Podaj również -n")
        exit()

    if args.n and not args.o:
        print("Podaj również -o")
        exit()

    return args


def read_tree(args):
    if args.t:
        return args.t

    if args.f:
        file = open(args.f, "r")
        tree = file.read().strip()
        file.close()
        return tree

#2. parsowanie drzewa
def parse_biopython(newick_str):
    with open("temp_tree.nwk", "w") as plik:
        plik.write(newick_str)
    return Phylo.read("temp_tree.nwk", "newick")


def change_label(tree, old_label, new_label):
    # with Biopython
    for leaf in tree.get_terminals():
        if leaf.name == old_label:
            leaf.name = new_label
            return 

    print("Nie znaleziono liścia", old_label)


def main():
    args = parse_args()
    tree = read_tree(args)

    # 4. Zmiana etykiety liścia
    if args.o and args.n:
        change_label(tree, args.o, args.n)

    print(tree)

if __name__ == "__main__":
    main()

def change_label(tree, old_label, new_label):
    # with Biopython
    for leaf in tree.get_terminals():
        if leaf.name == old_label:
            leaf.name = new_label
            return 

    print("Nie znaleziono liścia", old_label)


def main():
    args = parse_args()
    tree = read_tree(args)

    # 4. Zmiana etykiety liścia
    if args.o and args.n:
        change_label(tree, args.o, args.n)

    print(tree)

if __name__ == "__main__":
    main()
