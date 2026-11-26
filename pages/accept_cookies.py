
from playwright.sync_api import expect

class AcceptCookies:
    def __init__(self,page):
        self.page=page
        self.accepteer_button=page.locator('//button[@data-cs-button="accept_all"]')

    def accepteer_button_click(self):
            expect(self.accepteer_button).to_be_visible()
            expect(self.accepteer_button).to_be_enabled()
            self.accepteer_button.click()
            expect(self.accepteer_button).to_be_hidden()
            print('Cookies accepted')