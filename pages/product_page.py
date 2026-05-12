class ProductPage:

    def __init__(self,page):
        self.page = page

    def add_product(self):
        self.page.click("//input[@value = 'Add to Cart]")

    def open_cart(self):
        self.page.click("//a[@href='https://sauce-demo.myshopify.com/collections/frontpage/products/grey-jacket#']")
