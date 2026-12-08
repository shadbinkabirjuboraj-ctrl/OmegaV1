from download_html import *

def test_search_page():
    result = search_page("python")

    assert isinstance(result, list)

    required_keys = ["Title", "Description", "URL", "Text"]

    for x in result:
        for y in required_keys:
            assert y in x
