#!/usr/bin/env python3

import argparse

def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("-t", help="drzewo przekazane jako argument")
    parser.add_argument("-f", help="drzewo wczytane z pliku zawierającego jedno drzewo")

    args = parser.parse_args()

    if args.t and args.f:
        print("Przekaż tylko jedno drzewo: -t lub -f")
        exit()

    if args.t and args.f:
        print("Należy podać -t lub -f")
        exit()

    return args

