class ProductSubCategories:
    def __init__(self,page):
        self.page=page
        self.fotocamera_submenu=page.locator('(//a[@href="/pages/fotocamera"])[5]')
        self.systemcamera_submenu=page.locator('(//a[@href="/collections/systeemcamera"])[4]')
        self.objectieven_submenu=page.locator('(//a[@href="/pages/objectieven"])[5]')
        self.videocamera_submenu=page.locator('(//a[@href="/pages/videocamera"])[5]')
        self.drones_submenu=page.locator('(//a[@href="/pages/drones"])[1]')
        self.stateiven_submenu=page.locator('(//a[@href="/pages/statieven"])[5]')
        self.printers_submenu=page.locator('(//a[@href="/collections/printers"])[3]')
        self.geheguen_submenu=page.locator('(//a[@href="/pages/geheugen-en-opslag"])[5]')
        self.verrikejkers_submenu=page.locator('(//a[@href="/pages/verrekijkers"])[5]')
        self.tassen_submenu=page.locator('(//a[@href="/pages/tassen"])[5]')
        self.studio_submenu=page.locator('(//a[@href="/pages/studio"])[3]')
        self.submenu=[self.fotocamera_submenu,self.systemcamera_submenu,self.objectieven_submenu,self.videocamera_submenu,self.drones_submenu,
                      self.stateiven_submenu,self.printers_submenu,self.geheguen_submenu,self.verrikejkers_submenu,self.tassen_submenu,
                      self.studio_submenu]

    def submenu_clicking(self):
        for i in self.submenu:
            i.click()
            self.page.wait_for_load_state("load")
            self.page.go_back()
        print('All the Navigation submenus are opening as expected')
        
    