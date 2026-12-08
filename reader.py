#!/usr/bin/env python3

import argparse

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file")

    parser.add_argument("-t", help="drzewo przekazane jako argument")
    parser.add_argument("-f", help="drzewo wczytane z pliku zawierającego jedno drzewo")

    return parser.parse_args()

