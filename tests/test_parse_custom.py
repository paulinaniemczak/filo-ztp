from Bio import Phylo
from reader import parse_custom

def test_parse_custom():
    assert parse_custom("((a,c),b);") == ["a", "c", "b"]
