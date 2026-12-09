import pathlib
import pytest
from playwright.sync_api import Page, expect


class TestRevealApp:
    @pytest.fixture
    def app_url(self) -> str:
        html_path = pathlib.Path(__file__).parent.resolve() / "index.html"
        return html_path.as_uri()

    def test_button_reveals_message(self, page: Page, app_url: str):
        page.goto(app_url)

        button = page.locator("#reveal-btn")
        message = page.locator("#message")

        # 1. Verify the message is initially hidden
        expect(message).to_be_hidden()

        # 2. Click the button
        button.click()

        # 3. Verify the message becomes visible with the expected text
        expect(message).to_be_visible()
        expect(message).to_have_text("Hello! The new text has appeared.")