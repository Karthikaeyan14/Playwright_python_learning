from playwright.sync_api import expect,Page

class Screen:
    def __init__(self,page):
        self.page=page
        self.add_to_cart=self.page.locator("//button[text()=' Add To Cart']")
        self.product_add=self.page.locator("//div[@aria-label='Product Added To Cart']")


    def search_product(self,enter_product):
        search_box=self.page.locator("//div[@class='py-2 border-bottom ml-3']//input[@placeholder='search']")
        search_box.fill(enter_product)
        #search_box.fill()
        search_box.press("Enter")


    def valid_product(self,product_name):
        return self.page.locator(".card-body h5 b").filter(has_text=product_name)
        #return self.page.locator("#res")

    def no_product(self):
        return self.page.locator("//div[@aria-label='No Products Found']")

    def price_range(self,min_price,max_price):
        enter_price_1=self.page.locator("(//input[@placeholder='Min Price'])[2]")
        enter_price_1.fill(min_price)
        enter_price_1.press('Enter')
        enter_price_2=self.page.locator("(//input[@placeholder='Max Price'])[2]")
        enter_price_2.fill(max_price)
        enter_price_2.press('Enter')

    def click_add(self):
        self.add_to_cart.first.click()

    def message_occur(self):
        return self.product_add
    
    
    def cart_no(self):
        return self.page.get_by_role("button", name="Cart 1")
    
    def cart_button(self):
        self.page.get_by_role("button", name="Cart 1").click()