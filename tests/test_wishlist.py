import pytest

from pages.wishlist import wishlist

@pytest.mark.smoke

def test_wishlist_item(page):
    wishlist_obj=wishlist(page)
    wishlist_obj.verify_wishlist_item("Sony A7 V body")
