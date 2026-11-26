import pytest

from pages.product_subcategories import ProductSubCategories


@pytest.mark.smoke
def test_NavigationMenu(page):
    navigation_obj=ProductSubCategories(page)
    navigation_obj.submenu_clicking()