
from argparse import Namespace
from reader import read_tree


def test_read_tree_from_argument():
    args = Namespace(t="((a,c),b);", f=None)

    tree = read_tree(args)

    assert tree == "((a,c),b);"


def test_read_tree_from_file(tmp_path):
    file = tmp_path / "in.txt"
    file.write_text("((a,c),b);")

    args = Namespace(t=None, f=str(file))

    tree = read_tree(args)

    assert tree == "((a,c),b);"
