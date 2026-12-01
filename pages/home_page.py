from playwright.sync_api import Page,expect

class homepage:
    def __init__(self,page:Page):
        self.page=page
        self.started=    page.get_by_role("link", name="Get Started")
    
    def check_homepage(self):
        self.started.clicks()
        expect(self.page.get_by_role("heading", name="Create Account")).to_be_visible()

