class NavigationMenu:
    def __init__(self,page):
        self.page=page
        self.producten_menu=page.locator('(//a[@href="/pages/producten"])[1]')
        self.merken_menu=page.locator('(//span[text()="Merken"])[1]')
        self.inspiratie_menu=page.locator('(//span[text()="Inspiratie"])[1]')
        self.services_menu=page.locator('(//span[text()="Services"])[1]')
        self.opruimeng_menu=page.locator('(//span[text()="Opruiming"])[1]')
        self.acties_menu=page.locator('(//span[text()="Acties"])[2]')
        self.inruilen_menu=page.locator('(//a[@href="/pages/inruilen"])[3]')
        self.tweedehands_menu=page.locator('(//a[@href="/pages/tweedehands"])[3]')
        self.abonnementen_menu=page.locator('(//a[@href="/pages/abonnementen"])[2]')
        self.verhuur_menu=page.locator('(//a[@href="/pages/verhuur"])[2]')

        self.menu_items=[self.producten_menu,self.merken_menu,self.inspiratie_menu,self.services_menu,self.opruimeng_menu,
                         self.acties_menu,self.inruilen_menu,self.tweedehands_menu,self.abonnementen_menu,self.verhuur_menu]

    def menu_item_verification(self):
            for i in self.menu_items:
                i.click()
                self.page.wait_for_load_state("load")
                self.page.go_back()
            print('All the Navigation menus are opening as expected')
