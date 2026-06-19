export const logger = {
  section: (msg) => console.log('SECTION:', msg),
  step: (num, msg) => console.log('STEP', num, ':', msg),
  info: (msg) => console.log('INFO:', msg),
  success: (msg) => console.log('SUCCESS:', msg),
};
