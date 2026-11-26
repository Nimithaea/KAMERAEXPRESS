class Producten:
    def __init__(self,page):
        self.page=page
        #self.accepteer_button=page.locator(' //button[@data-cs-button="accept_all"]')
        self.producten_menu=page.locator('(//a[@href="/pages/producten"])[1]')
        self.fotocamera_menu=page.locator('(//a[@href="/pages/fotocamera"])[1]')
        self.systemcamera_menu=page.locator('(//a[@href="/collections/systeemcamera"])[2]')
        # self.sonya7v=page.locator('(//a[@href="/products/sony-a7-v-body"])[2]')
        # self.addtocart=page.locator('(//span[text()="In winkelwagen"])[1]')
        self.wishlist_button=page.get_by_role("listitem").filter(has_text="Sony A7 V body Nú extra").get_by_label("Toevoegen aan verlanglijstje")
        self.addtocart_button=page.locator('(//button[@aria-label="In winkelwagen"])[1]')

    # def accepteer_button_click(self):
    #     self.accepteer_button.click()
    #     print('Cookies accepted')


    def navigate_to_systemcamera(self):
        self.producten_menu.hover()
        self.fotocamera_menu.hover()
        self.systemcamera_menu.click()
        print('System Camera page is Opened')

    def add_to_wishlist(self):
        self.wishlist_button.click()
        print('Item added to Wishlist successfully')    

    def add_to_cart(self):
        self.addtocart_button.click()
        print('Item added to Cart successfully')




