
import os
from pathlib import Path

import pytest
import pytest_html
import allure

from playwright.sync_api import sync_playwright
from allure_commons.types import AttachmentType

from config import BASE_URL


# --------------------------------------------------
# PLAYWRIGHT BROWSER FIXTURE
# --------------------------------------------------

@pytest.fixture(scope="session")
def page(request):

    p = sync_playwright().start()
    browser = None
    context = None

    # Detect GitHub Actions, Jenkins or other CI environments
    is_ci = (
        os.getenv("CI", "false").lower() == "true"
        or os.getenv("JENKINS_URL") is not None
        or os.getenv("BUILD_NUMBER") is not None
    )

    try:
        # Visible browser locally, headless browser in CI
        browser = p.chromium.launch(headless=is_ci)

        context = browser.new_context(
            ignore_https_errors=True
        )

        page = context.new_page()

        page.goto(BASE_URL)
        page.wait_for_load_state("load")

        yield page

    finally:
        # Ensure resources are cleaned up
        if context:
            context.close()

        if browser:
            browser.close()

        p.stop()


# --------------------------------------------------
# AUTOMATIC SCREENSHOT CAPTURE ON TEST FAILURE
# --------------------------------------------------

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    # Preserve existing pytest-html attachments
    extra = getattr(report, "extras", [])

    # Capture screenshot only when actual test execution fails
    if report.when == "call" and report.failed:

        page = item.funcargs.get("page")

        if page:

            try:
                # Create screenshots directory
                screenshots_dir = Path("screenshots")
                screenshots_dir.mkdir(exist_ok=True)

                # Generate screenshot filename
                file_name = screenshots_dir / f"{item.name}.png"

                # Capture screenshot and save locally
                screenshot_bytes = page.screenshot(
                    path=str(file_name)
                )

                # Attach screenshot to pytest-html report
                extra.append(
                    pytest_html.extras.image(str(file_name))
                )

                # Attach screenshot to Allure report
                allure.attach(
                    screenshot_bytes,
                    name=f"{item.name} - Failure Screenshot",
                    attachment_type=AttachmentType.PNG
                )

                print(f"\nScreenshot captured: {file_name}")

            except Exception as error:
                print(f"\nScreenshot capture failed: {error}")

    # Update pytest-html report
    report.extras = extra
