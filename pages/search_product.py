from playwright.sync_api import expect

class SearchProduct:
    def __init__(self,page):
        self.page=page
        self.search=page.locator('//input[@id="header-search-input"]')
        self.sony_results = page.locator("a.product-card__link")
        self.heading = page.locator('//h1[text()="Zoekresultaten voor \'Sony\'"]')

    def search_product_item(self):
        self.search.click()
        self.search.fill('Sony')
        self.search.press('Enter')
        #expect(self.heading).to_be_visible()
        #expect(self.heading).to_contain_text('Sony')
        if self.sony_results.filter(has_text="Sony").count() > 0:
            print('Search is working Fine')
        else:
            print('Search is not working')
        # expect(self.page.get_by_text("Sony", exact=False).first).to_be_visible()
        # expect(self.page.locator('//span[text()="Sony NP-FZ100 Oplaadbare Accu (NPFZ100.CE)"]')).to_be_visible()


