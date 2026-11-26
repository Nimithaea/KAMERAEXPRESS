import pytest

from pages.accept_cookies import AcceptCookies


@pytest.mark.smoke
def test_accepteer_button_click(page):
    accpt_obj=AcceptCookies(page)
    accpt_obj.accepteer_button_click()
