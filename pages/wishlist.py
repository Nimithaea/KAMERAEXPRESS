from playwright.sync_api import Page, expect

class wishlist:
    def __init__(self,page):
        self.page=page

        self.wishlist_page=page.locator('//a[@href="/pages/verlanglijstje"]')
    #     self.wishlist_item=page.locator('(//p[text()="Sony A7 V body"])[1]')

    # def verify_wishlist_item(self):
    #     expect(self.wishlist_item).to_be_visible()

    def verify_wishlist_item(self, product_name):
        self.wishlist_page.click()
        self.page.wait_for_load_state("domcontentloaded")
        self.product = self.page.locator("main").locator(f'//p[normalize-space()="{product_name}"]')
        expect(self.product.first).to_be_visible()
        #self.product = self.page.locator( f'//p[normalize-space()="{product_name}"]')
        #expect(self.product).to_be_visible()