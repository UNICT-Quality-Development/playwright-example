from playwright.sync_api import Page

class ProfilePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.student_id = page.get_by_test_id("profile-student-id")

    def goto(self) -> None:
        self.page.goto("/profile")
        