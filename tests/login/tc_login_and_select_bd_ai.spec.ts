import { test, expect } from '@playwright/test';
import { logger } from '../../src/client/urgift-voucher/utils/logger';

test.describe('Login and Select BD AI Model @login @smoke @p0', () => {
  test('should allow a user to log in and select the BD AI model', async ({ page }) => {
    logger.section('TEST: Login and Select BD AI Model');

    // Step 1: Navigate
    logger.step(1, 'Navigate to Login Page');
    await page.goto('https://chat.urbox.services/login');
    
    // Step 2: Input (AI Selectors)
    logger.step(2, 'Input Credentials');
    await page.fill('input[name="email"]', '2khoa@yopmail.com');
    await page.fill('input[name="password"]', 'khoa2');

    // Step 3: Click Sign In
    logger.step(3, 'Click Sign In');
    await page.click('button[type="submit"]');
    
    // Step 4: Click Model Dropdown
    logger.step(4, 'Click Model Dropdown');
    await page.locator('div.model-selector-dropdown-arrow').click();

    // Step 5: Select "BD AI" Model
    logger.step(5, 'Select "BD AI" Model');
    await page.locator('text="BD AI"').click();
    
    logger.success('🎉 Successfully selected "BD AI" model.');
  });
});
