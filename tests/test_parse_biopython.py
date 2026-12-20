from Bio import Phylo
from reader import parse_biopython

    def test_parse_biopython():
        tree = parse_biopython("((a,c),b);")
        assert [l.name for l in tree.get_terminals()] == ["a", "c", "b"]
