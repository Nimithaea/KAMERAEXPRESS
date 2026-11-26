import pytest

from pages.search_product import SearchProduct

@pytest.mark.smoke
def test_search_item(page):
    search_obj=SearchProduct(page)
    search_obj.search_product_item()