from reader import parse_biopython

def test_parse_biopython():
    tree = parse_biopython("((a,c),b);")
    assert [leaf.name for leaf in tree.get_terminals()] == ["a", "c", "b"]
