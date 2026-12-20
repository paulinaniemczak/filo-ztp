from reader import save_tree, parse_biopython

def test_save_tree(tmp_path):
    tree = parse_biopython("((a,c),b);")
    output_file = tmp_path / "out.nwk"
    save_tree(tree, output_file)

    assert output_file.exists()
