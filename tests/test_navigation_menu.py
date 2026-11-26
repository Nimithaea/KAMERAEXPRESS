import pytest

from pages.navigation_menu import NavigationMenu


@pytest.mark.smoke
def test_NavigationMenu(page):
    navigation_obj=NavigationMenu(page)
    navigation_obj.menu_item_verification()