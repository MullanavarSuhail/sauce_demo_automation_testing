class CartPage:
    def __init__(self, page):
        self.page = page


    def  checkout(self):
        self.page.click("#checkout")

    def enter_details(self):
        self.page.fill("//input[@name='firstName]", 'Suhail')
        self.page.fill("//input[@name='lastName']", 'M')
        self.page.fill("//input[@name='postalCode']", '582101')

        