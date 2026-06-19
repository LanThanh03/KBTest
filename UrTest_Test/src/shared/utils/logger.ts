export const logger = {
  section: (msg: string) => console.log(`\n=== ${msg} ===`),
  step: (num: number, msg: string) => console.log(`Step ${num}: ${msg}`),
  info: (msg: string) => console.log(`[INFO] ${msg}`),
  success: (msg: string) => console.log(`[SUCCESS] ${msg}`),
};