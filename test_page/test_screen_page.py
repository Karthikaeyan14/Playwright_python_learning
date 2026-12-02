import pytest
from playwright.sync_api import expect,Page
from pageobjectmodel.login import login
from pageobjectmodel.screen_page import Screen
import openpyxl


login_data=[]
workbook=openpyxl.load_workbook("./test_data/product_details.xlsx")
sheet=workbook.active


for row in sheet.iter_rows(min_row=2,values_only=True):
    ProductName,Validity=row
    login_data.append((str(ProductName or " "),str(Validity or " ")))

@pytest.mark.parametrize("ProductName,Validity",login_data)
def test_valid_invalid_product(page:Page,ProductName,Validity):
    login_page=login(page)
    login_page.navigation()
    login_page.enter_username("karthi1412@gmail.com","KARTHIKAEYANr@14")
    login_page.login_click()
    expect(page).to_have_url("https://rahulshettyacademy.com/client/#/dashboard/dash")
    screen=Screen(page)
    screen.search_product(ProductName)
    
    if Validity == "Valid":
        
         expect(screen.valid_product(ProductName)).to_have_text(ProductName)
    
    else:
        expect(screen.no_product()).to_be_visible()
        

        
@pytest.mark.valid_price
def test_search_valid_price(page:Page):
    login_page=login(page)
    login_page.navigation()
    login_page.enter_username("karthi1412@gmail.com","KARTHIKAEYANr@14")
    login_page.login_click()
    expect(page).to_have_url("https://rahulshettyacademy.com/client/#/dashboard/dash")
    screen=Screen(page)
    screen.price_range('2200','55000')
    print(screen.valid_product())



@pytest.mark.add_product
def test_add_product(page:Page):
    login_page=login(page)
    login_page.navigation()
    login_page.enter_username("karthi1412@gmail.com","KARTHIKAEYANr@14")
    login_page.login_click()
    expect(page).to_have_url("https://rahulshettyacademy.com/client/#/dashboard/dash")
    screen=Screen(page)
    screen.search_product('ZARA COAT 3')
    screen.click_add()
    expect(screen.message_occur()).to_be_visible()
    expect(screen.cart_no()).to_contain_text("1")
