from lingua_levenshtein import distance, operations, similarity


def test_classic_example():
    assert distance("kitten", "sitting") == 3


def test_empty_strings():
    assert distance("", "abc") == 3
    assert similarity("", "") == 1.0
    assert similarity("", "abc") == 0.0


def test_similarity_bounds():
    assert similarity("same", "same") == 1.0
    assert 0 <= similarity("cat", "cut") <= 1


def test_operations_are_minimal():
    ops = operations("kitten", "sitting")
    assert len(ops) == 7
    assert ops[0] == ("replace", "k", "s")
    assert ("insert", "", "g") in ops
