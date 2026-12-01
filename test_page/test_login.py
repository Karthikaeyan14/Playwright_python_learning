import pytest
from pageobjectmodel.login import login
from pageobjectmodel.screen_page import Screen
from playwright.sync_api import Page, expect
import csv
from pathlib import Path

#Base_dir=Path(__file__).resolve().parent.parent 
CSV_File="./test_data/result.csv"
login_data=[]

with open(CSV_File,newline="",encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)
        login_data.append((row["username"], row["password"], row["validity"]))
        
@pytest.mark.parametrize("username,password,validity",login_data)
@pytest.mark.valid_login_details

def test_valid(page:Page,username,password,validity):
    login_page=login(page)
    login_page.navigation()
    login_page.enter_username(username,password)
    login_page.login_click()
    if validity=="valid":
        expect(page).to_have_url("https://rahulshettyacademy.com/client/#/dashboard/dash")
    else:
        expect(login_page.error()).to_be_visible()


"""@pytest.mark.invalid_login_details
def test_invalid(page:Page):
    
    login_page=login(page)
    login_page.navigation()
    login_page.enter_username("karthi1412@gmail.com","learning1")
    login_page.login_click()
    
    #(login_page.error())"""

@pytest.mark.empty_login_details
def test_empty(page:Page):  
    login_page=login(page)
    login_page.navigation()
    login_page.enter_username("","")
    login_page.login_click()
    expect(login_page.email_requried()).to_be_visible()
    expect(login_page.password_required()).to_be_visible()


@pytest.mark.invalid_email_details
def test_invalid_email(page:Page):
    login_page=login(page)
    login_page.navigation()
    login_page.enter_username("karthi","learning")
    login_page.login_click()
    expect(login_page.valid_email()).to_be_visible()
    a=login_page.valid_email()
    print(a.text_content())
    print(a.inner_text())