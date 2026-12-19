from Bio import Phylo
from reader import change_label


def test_change_label(tmp_path):
    file = tmp_path / "tree.txt"
    file.write_text("((a,c),b);")

    tree = Phylo.read(file, "newick")

    change_label(tree, "a", "z")

    labels = [leaf.name for leaf in tree.get_terminals()]
    assert labels == ["z", "c", "b"]