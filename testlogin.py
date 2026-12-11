from playwright.sync_api import Page , expect

BASE_URL = "https://paywint-qa.netlify.app/app/login.html"
def test_valid_login(page: Page):
    page.goto(BASE_URL)
    page.get_by_placeholder("Enter username").fill("student")
    page.get_by_placeholder("Enter password").fill("Password123")
    page.get_by_role("button" , name = "Log in").click()

    expect(page).to_have_url(
        "https://paywint-qa.netlify.app/app/dashboard.html"
    )

def test_invalid_login(page : Page ):
    page.goto(BASE_URL)
    page.get_by_placeholder("Enter username").fill("")
    page.get_by_placeholder("Enter password").fill("")
    page.get_by_role("button" , name="Log in").click()

    expect(page).to_have_url(
        BASE_URL
    )
    

    






