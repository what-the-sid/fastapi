import malpy


def test_apps_and_library_use_the_same_words():
    names = malpy.word_list("fastapi/routing.mal")
    assert names
    for english, words in malpy.FASTAPI.items():
        assert names.to_mal(english) == words[0]
