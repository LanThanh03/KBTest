import { test, expect } from '@playwright/test';

const URL = 'https://chat.urbox.dev/';
const BROWSER_COUNT = 10; // Mở 10 tab/trình duyệt

// Tạo ra 10 luồng cùng sử dụng 1 tài khoản 2khoa
const USERS = Array.from({ length: BROWSER_COUNT }, (_, i) => ({
  id: i + 1,
  email: '2khoa@yopmail.com',
  password: 'khoa2'
}));

const QUESTIONS = [
  'Thanh toán rồi mà điểm UP chưa lên là sao vậy ạ?',
  'em k nhận được mã OTP á, em nên làm gì',
  'Làm sao để sử dụng voucher UrBox tại cửa hàng?',
  'Cho mình hỏi cách xem lại lịch sử đổi quà với ạ.',
  'App cứ báo lỗi kết nối khi mình quét mã QR là sao nhỉ?',
  'Làm sao thiết kế hệ thống đếm số lượt xem video theo thời gian thực cho 5 triệu người xem đồng thời?',
  'Tối ưu hệ thống realtime notification khi user online/offline liên tục.',
  'Mô phỏng batch xử lý dữ liệu lớn nhưng phải đảm bảo exactly-once.',
  'Giải thích ưu/nhược điểm của kiến trúc event-driven trong hệ thống lớn.',
  'Làm sao bảo vệ API công khai khỏi bị DDoS mức 5 triệu req/phút.',
  'Tối ưu message queue khi consumer bị nghẽn CPU.',
  'Thiết kế hệ thống tính toán tỉ lệ chuyển đổi theo thời gian thực.',
  'Cách detect và giảm thiểu cascading failure trong microservices.',
  'Thiết kế file-processing system xử lý 100.000 PDF/phút.',
  'Giải thích watermark trong thuật toán xử lý dữ liệu streaming.'
];

test.describe.parallel('Test 10 luồng cùng lúc với 1 account', () => {

  USERS.forEach((user) => {

    test(`Luồng ${user.id} - ${user.email}`, async ({ page }) => {

      test.setTimeout(600000); 

      console.log(`BẮT ĐẦU LUỒNG ${user.id}`);

      // ===== LOGIN =====
      await page.goto(URL);

      await page.fill('#email', user.email);
      await page.fill('#password', user.password);

      await page.getByRole('button', { name: /Đăng nhập|Sign in/i }).click();

      const editor = page.locator('//div[contains(@class,"ProseMirror")]');

      await expect(editor).toBeVisible({ timeout: 25000 });

      console.log(`✅ Luồng ${user.id} login OK`);

      // ===== FUNCTION CHỜ BOT XONG =====
      async function waitForBotDone() {
        let prev = '';
        let stable = 0;

        // Tăng từ 30 lên 60 giây để chờ bot suy nghĩ mấy câu khó
        for (let i = 0; i < 60; i++) {
          const text = await page.locator('body').innerText();

          if (text === prev) {
            stable++;
          } else {
            stable = 0;
          }

          if (stable >= 2) return;

          prev = text;
          await page.waitForTimeout(1000);
        }
      }

      // ===== LOOP =====
      for (const question of QUESTIONS) {

        if (page.isClosed()) break;

        console.log(`Luồng ${user.id} hỏi: ${question}`);

        await editor.click();
        await page.keyboard.press('Control+A');
        await page.keyboard.press('Backspace');
        await page.keyboard.press('Enter');

        await page.keyboard.type(question, { delay: 10 });
        await page.keyboard.press('Enter');

        await waitForBotDone();
      }

      // ===== CHỜ CUỐI =====
      console.log(`Luồng ${user.id} chờ kết thúc...`);
      await page.waitForTimeout(5000);

      console.log(`DONE LUỒNG ${user.id}`);
    });

  });

});