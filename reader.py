#!/usr/bin/env python3

import argparse

def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("-t", help="drzewo przekazane jako argument")
    parser.add_argument("-f", help="drzewo wczytane z pliku zawierającego jedno drzewo")
    parser.add_argument("-o", help="stara etykieta liścia")
    parser.add_argument("-n", help="nowa etykieta liścia")

    args = parser.parse_args()

    if args.t and args.f:
        print("Przekaż tylko jedno drzewo: -t lub -f")
        exit()

    if args.t and args.f:
        print("Należy podać -t lub -f")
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



def main():
    args = parse_args()
    tree = read_tree(args)

    print(tree)

if __name__ == "__main__":
    main()