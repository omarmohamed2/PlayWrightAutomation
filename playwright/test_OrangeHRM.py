import time

from playwright.sync_api import Page, expect, Playwright, sync_playwright


def test_InvalidLogin(playwright):

    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").fill("admin")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_role("alert")).to_have_text("Invalid credentials")


def test_LoginMyinfoPost(playwright):

    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    # Valid Login
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()


    # Change My Information
    page.get_by_role("link", name="My Info").click()
    page.get_by_role("textbox", name="First Name").fill("Omar")
    page.get_by_role("textbox", name="Middle Name").fill("Mohamed")
    page.get_by_role("textbox", name="Last Name").fill("Ali")


    # Make a Post
    page.get_by_role("link", name="Buzz").click()
    page.get_by_role("textbox", name="What's on your mind?").fill("hello to my playwright automation project")
    page.get_by_role("button", name="Post", exact=True).click()






































