from playwright.sync_api import Page, expect
from pytest_bdd import given, parsers, scenarios, then, when

from pages.login_page import LoginPage
from pages.profile_page import ProfilePage

scenarios("features/profile.feature")

@given(parsers.parse('I am logged in as "{username}" with password "{password}"'))
def logged_in(page: Page, username: str, password: str) -> None:
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login(username, password)

@when("I go to the profile page", target_fixture="profile_page")
def go_to_profile(page: Page) -> ProfilePage:
    profile_page = ProfilePage(page)
    profile_page.goto()
    return profile_page

@then(parsers.parse('I see the student ID "{student_id}"'))
def see_student_id(profile_page: Page, student_id: str) -> None:
    expect(profile_page.student_id).to_be_visible()
    expect(profile_page.student_id).to_have_text(student_id)