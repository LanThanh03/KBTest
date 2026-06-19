import { test, expect } from "@playwright/test";
import { logger } from "./src/shared/utils/logger"; // Update to local path for now

test.describe("Thêm quà giftset @ui @smoke @p0", () => {
  test("should successfully add gift to giftset", async ({ page }) => {
    logger.section("TEST: Thêm quà giftset");

    // Login Flow
    logger.step(0, "Login to UrBox Admin");
    await page.goto("https://hub.urbox.dev/admin/", {
      waitUntil: "networkidle",
      timeout: 30000,
    });

    // Fill login credentials
    await page.fill('input[type="email"]', "thuy.ptt@urbox.vn");
    await page.fill('input[type="password"]', "123456");
    logger.info("Credentials entered: thuy.ptt@urbox.vn");

    // Click login button
    const loginButtonSelectors = [
      'button:has-text("Sign in")',
      'button:has-text("Đăng nhập")',
      'button[type="submit"]',
      'input[type="submit"]',
    ];

    let loginClicked = false;
    for (const selector of loginButtonSelectors) {
      const loginButton = page.locator(selector).first();
      if (await loginButton.isVisible({ timeout: 2000 }).catch(() => false)) {
        await loginButton.click();
        loginClicked = true;
        logger.info(`Login clicked using selector: ${selector}`);
        break;
      }
    }

    if (!loginClicked) {
      await page.locator('input[type="password"]').press("Enter");
      logger.info("Login triggered by pressing Enter in password field");
    }

    await page.waitForLoadState("networkidle");
    await expect(page.locator('input[type="email"]').first()).toBeHidden({
      timeout: 15000,
    });
    await expect(page.getByText(/Dashboard|Hi,|Xin chào/i).first()).toBeVisible(
      {
        timeout: 15000,
      },
    );
    logger.success("Successfully logged in to UrBox Admin");
    await test.info().attach("Step 0 - Login Success", {
      body: await page.screenshot({ fullPage: true }),
      contentType: "image/png",
    });

    // Step 1: Navigate to giftset page
    logger.step(1, "Navigate to giftset page");
    await page.goto("https://hub.urbox.dev/admin/gift/set/7940", {
      waitUntil: "networkidle",
      timeout: 30000,
    });
    logger.info("Navigated to giftset page (ID: 7942)");
    await test.info().attach("Step 1 - Navigate to Giftset Page", {
      body: await page.screenshot({ fullPage: true }),
      contentType: "image/png",
    });

    // Step 2: Click dropdown "ID/Tên quà con"
    logger.step(2, 'Click dropdown "ID/Tên quà con"');
    const giftComboCandidates = [
      page.getByRole("combobox", { name: /ID\/Tên quà con/i }).nth(1),
      page.getByRole("combobox", { name: /ID\/Tên quà con/i }).first(),
      page.locator('[aria-label="ID/Tên quà con"]').nth(1),
      page.locator('[aria-label="ID/Tên quà con"]').first(),
      page
        .locator(':text("Thêm quà")')
        .locator("..")
        .getByRole("combobox")
        .first(),
    ];

    let dropdownOpened = false;
    let activeDropdown = giftComboCandidates[0];
    for (const candidate of giftComboCandidates) {
      if (await candidate.isVisible({ timeout: 2000 }).catch(() => false)) {
        await candidate.click();
        activeDropdown = candidate;
        dropdownOpened = true;
        logger.info("Dropdown opened via combobox selector");
        break;
      }
    }

    if (!dropdownOpened) {
      throw new Error('Could not find dropdown "ID/Tên quà con"');
    }

    await page.waitForTimeout(500); // Wait for dropdown animation
    logger.info("Dropdown opened");
    await test.info().attach("Step 2 - Dropdown Opened", {
      body: await page.screenshot({ fullPage: true }),
      contentType: "image/png",
    });

    // Step 3: Input "100" in search field
    logger.step(3, 'Input "100" in dropdown search');
    const searchInputCandidates = [
      page
        .locator(".select2-container--open input.select2-search__field")
        .first(),
      page.locator("input.select2-search__field").first(),
      page.getByRole("textbox").last(),
    ];

    let searchFilled = false;
    for (const searchInput of searchInputCandidates) {
      if (await searchInput.isVisible({ timeout: 1500 }).catch(() => false)) {
        await searchInput.fill("100");
        searchFilled = true;
        logger.info('Search value "100" entered in dropdown search input');
        break;
      }
    }

    if (!searchFilled) {
      await activeDropdown.click();
      await page.keyboard.type("100");
      searchFilled = true;
      logger.info('Search value "100" entered via keyboard fallback');
    }

    await page.waitForTimeout(500); // Wait for search results
    logger.info('Search value "100" entered');
    await test.info().attach("Step 3 - Input Search Value", {
      body: await page.screenshot({ fullPage: true }),
      contentType: "image/png",
    });

    // Step 4: Select gift "100 - Nón Gấu - (Ẩn)"
    logger.step(4, 'Select gift "100 - Nón Gấu - (Ẩn)"');
    const giftOptionCandidates = [
      page
        .getByRole("treeitem", { name: /100\s*-\s*Nón\s*Gấu\s*-\s*\(Ẩn\)/i })
        .first(),
      page.getByRole("treeitem", { name: /100\s*-\s*Nón\s*Gấu/i }).first(),
      page.getByRole("treeitem", { name: /Nón\s*Gấu/i }).first(),
      page
        .locator(".select2-container--open .select2-results__option", {
          hasText: /100\s*-\s*Nón\s*Gấu/i,
        })
        .first(),
      page
        .locator('.select2-container--open [role="option"]', {
          hasText: /100\s*-\s*Nón\s*Gấu/i,
        })
        .first(),
      page.getByRole("option", { name: /100\s*-\s*Nón\s*Gấu/i }).first(),
      page
        .locator("li", {
          hasText: /100\s*-\s*Nón\s*Gấu|Nón\s*Gấu/i,
        })
        .first(),
    ];

    let giftSelected = false;
    for (const giftOption of giftOptionCandidates) {
      if (await giftOption.isVisible({ timeout: 2000 }).catch(() => false)) {
        await giftOption.click();
        giftSelected = true;
        logger.info("Gift selected from visible dropdown option");
        break;
      }
    }

    if (!giftSelected) {
      const giftOptionFallback = page.locator('[role="treeitem"]', {
        hasText: /100\s*-\s*Nón\s*Gấu|Nón\s*Gấu/i,
      });
      await expect(giftOptionFallback.first()).toBeVisible({ timeout: 5000 });
      await giftOptionFallback.first().click();
      logger.info("Gift selected using role=treeitem fallback");
    }

    await page.waitForTimeout(500);
    logger.success('Gift "100 - Nón Gấu - (Ẩn)" selected');
    await test.info().attach("Step 4 - Gift Selected", {
      body: await page.screenshot({ fullPage: true }),
      contentType: "image/png",
    });

    // Step 5: Click "Thêm" button
    logger.step(5, 'Click "Thêm" button');
    const addButtonCandidates = [
      activeDropdown
        .locator('xpath=following::button[normalize-space()="Thêm"][1]')
        .first(),
      page
        .locator("div", { hasText: /Thêm quà/i })
        .getByRole("button", { name: "Thêm" })
        .first(),
      page.getByRole("button", { name: "Thêm" }).first(),
    ];

    let addClicked = false;
    for (const addButton of addButtonCandidates) {
      if (await addButton.isVisible({ timeout: 2000 }).catch(() => false)) {
        await addButton.click();
        addClicked = true;
        logger.info('"Thêm" button clicked in add-gift section');
        break;
      }
    }

    if (!addClicked) {
      throw new Error('Could not find the correct "Thêm" button');
    }

    await page.waitForTimeout(1000); // Wait for action to complete
    logger.info('"Thêm" button clicked');
    await test.info().attach("Step 5 - Click Add Button", {
      body: await page.screenshot({ fullPage: true }),
      contentType: "image/png",
    });

    // Step 6: Click "Close" button to dismiss popup
    logger.step(6, 'Click "Close" button to dismiss popup');
    const closeButton = page.locator('button:has-text("Close")').first();
    if (await closeButton.isVisible({ timeout: 2000 }).catch(() => false)) {
      await closeButton.click();
      await page.waitForTimeout(500);
      logger.info("Popup closed");
    } else {
      logger.info("No popup to close or already closed");
    }
    await test.info().attach("Step 6 - Close Popup", {
      body: await page.screenshot({ fullPage: true }),
      contentType: "image/png",
    });

    // Step 7: Verify gift "Nón gấu" is displayed
    logger.step(7, 'Verify gift "Nón gấu" is displayed');
    const giftRow = page.locator("table tr", { hasText: /Nón\s*Gấu/i }).first();
    await expect(giftRow).toBeVisible({ timeout: 10000 });
    logger.success('✅ Gift "Nón gấu" is successfully displayed on the page');
    await test.info().attach("Step 7 - Verification Success", {
      body: await page.screenshot({ fullPage: true }),
      contentType: "image/png",
    });

    logger.success("🎉 Test completed: Gift successfully added to giftset");
  });
});