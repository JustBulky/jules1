
import time
from playwright.sync_api import sync_playwright, expect

def check_accessibility():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Wait for server to start
        time.sleep(3)

        try:
            page.goto("http://localhost:5173")
            print("Page loaded")

            # Check Chat Input Submit Button
            # Initially it might be disabled
            submit_button = page.locator("button[type='submit']")

            print(f"Submit button found: {submit_button.count()}")

            # Check for aria-label
            aria_label = submit_button.get_attribute("aria-label")
            print(f"Submit button aria-label: {aria_label}")

            # Check Settings Button (in Header)
            settings_button = page.locator("header button[title='Settings']")
            print(f"Settings button found: {settings_button.count()}")

            # Open Settings Modal to check Close button
            settings_button.click()

            # Wait for modal
            page.wait_for_selector("text=Settings")

            # The close button might not be visible if 'canClose' is false.
            # In SettingsModal.tsx: {canClose && (<button onClick={onClose}...)}
            # If settings are missing, canClose might be false?
            # Let's check logic.
            # Actually, usually settings modal forces open if config missing, and usually canClose is false then?
            # Let's check App.tsx later. But assuming we can see it or we might need to fake config.

            # For now, let's just see what we can find.
            close_buttons = page.locator("button svg.lucide-x").locator("..")
            if close_buttons.count() > 0:
                print("Close button found")
                print(f"Close button aria-label: {close_buttons.first.get_attribute('aria-label')}")
            else:
                print("Close button NOT found (maybe forcing settings setup?)")

            page.screenshot(path="verification/before_changes.png")
            print("Screenshot saved to verification/before_changes.png")

        except Exception as e:
            print(f"Error: {e}")
            page.screenshot(path="verification/error.png")
        finally:
            browser.close()

if __name__ == "__main__":
    check_accessibility()
