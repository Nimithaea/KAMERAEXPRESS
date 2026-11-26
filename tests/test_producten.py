import pytest

from pages.producten import Producten


# @pytest.mark.smoke
# def test_accepteer_button_click(page):
#     accpt_obj=Producten(page)
#     accpt_obj.accepteer_button_click()


@pytest.mark.smoke
def test_producten(page):
    prd_obj=Producten(page)
    prd_obj.navigate_to_systemcamera()
    prd_obj.add_to_wishlist()
    prd_obj.add_to_cart()