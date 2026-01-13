
from playwright.sync_api import sync_playwright

def verify_settings_modal():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Navigate to the app
        page.goto("http://localhost:5173")

        # The app might auto-open settings if config is missing (which it is)
        # Check if settings modal is visible
        try:
            settings_modal = page.locator("role=dialog")
            settings_modal.wait_for(state="visible", timeout=5000)
            print("Settings modal visible on load")

            # Take screenshot of settings modal
            page.screenshot(path="verification/settings_modal.png")

            # Verify accessibility attributes in the screenshot context?
            # Well, we can't verify attributes visually, but we can verify the modal looks correct
            # and verify attributes via code query

            title_id = settings_modal.get_attribute("aria-labelledby")
            modal_role = settings_modal.get_attribute("role")
            aria_modal = settings_modal.get_attribute("aria-modal")

            print(f"Role: {modal_role}")
            print(f"Aria-Modal: {aria_modal}")
            print(f"LabelledBy: {title_id}")

            close_button = page.get_by_label("Close settings")
            if close_button.count() > 0:
                print("Close button with aria-label found")
            else:
                 # It might not be visible if 'canClose' is false (which it is if config is missing)
                 print("Close button not visible (expected if config missing)")

            # Check labels
            label_url = page.locator("label[for='overseerrUrl']")
            input_url = page.locator("input#overseerrUrl")

            if label_url.count() > 0 and input_url.count() > 0:
                print("Overseerr URL label and input association found")

        except Exception as e:
            print(f"Error: {e}")
            # Take screenshot anyway
            page.screenshot(path="verification/error_state.png")

        browser.close()

if __name__ == "__main__":
    verify_settings_modal()
