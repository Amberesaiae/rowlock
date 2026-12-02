const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 2 });
  await p.goto('file://' + __dirname + '/frames.html');
  await p.evaluate(() => document.fonts.ready);
  for (const id of ['f1-title', 'f2-who-decides', 'f3-pipeline', 'f4-results', 'f5-decisions']) {
    await p.locator('#' + id).screenshot({ path: __dirname + '/' + id + '.png' });
  }
  await b.close();
})();
