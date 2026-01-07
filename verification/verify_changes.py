
import time
from playwright.sync_api import sync_playwright, expect

def verify_changes():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Wait for server to start
        time.sleep(3)

        try:
            page.goto("http://localhost:5173")
            print("Page loaded")

            # Check Chat Input Submit Button
            submit_button = page.locator("button[type='submit']")

            # Verify aria-label
            expect(submit_button).to_have_attribute("aria-label", "Send request")
            print("Verified: Submit button has correct aria-label")

            # Verify title
            expect(submit_button).to_have_attribute("title", "Send request")
            print("Verified: Submit button has correct title")

            # Check Settings Modal Inputs for accessibility
            # The modal is open by default

            # Check Overseerr URL Input
            overseerr_url_input = page.locator("#overseerrUrl")
            expect(overseerr_url_input).to_be_visible()

            # Verify it has a label associated
            # React renders 'htmlFor' as 'for' in the DOM
            label_url = page.locator("label[for='overseerrUrl']")
            expect(label_url).to_be_visible()
            print("Verified: Overseerr URL input has associated label")

            # Check Gemini API Key Input
            gemini_input = page.locator("#geminiApiKey")
            expect(gemini_input).to_be_visible()

            label_gemini = page.locator("label[for='geminiApiKey']")
            expect(label_gemini).to_be_visible()
            print("Verified: Gemini API Key input has associated label")

            # Take screenshot of the accessible modal
            page.screenshot(path="verification/accessible_modal.png")
            print("Screenshot saved to verification/accessible_modal.png")

        except Exception as e:
            print(f"Error: {e}")
            page.screenshot(path="verification/error_verify.png")
            raise e
        finally:
            browser.close()

if __name__ == "__main__":
    verify_changes()
