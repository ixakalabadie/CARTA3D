import { test, expect } from '@playwright/test';

test('example_test', async ({ page }) => {
  await page.goto('http://localhost:3002/');
  await page.waitForTimeout(5000);

  // open the cube. Modify if needed to match the actual file name in your test environment.
  await page.getByTitle('cubes').click();
  await page.getByTitle('generated_image.fits').click();
  await page.getByRole('button', { name: 'Load' }).click();

  // locate canvas to select region
  await page.waitForSelector('#raster-canvas', { state: 'visible', timeout: 10000 });
  const canvas = await page.locator('#raster-canvas');
  const box = await canvas.boundingBox();
  if (!box) throw new Error('Canvas bounding box not found');

  // create a region
  await page.getByTestId('rectangle-region-shortcut-button').click();
  await page.mouse.move(box.x + 336, box.y + 190, {steps: 30});
  await page.mouse.down();
  await page.mouse.move(box.x + X1, box.y + Y1, {steps: 50});
  await page.mouse.up();

  // open 3D rendering widget
  await page.locator('a.bp5-button[id="3DRenderingWidgetButton"]').click();
  await page.getByRole('button', { name: 'Cancel' }).click();
  await page.waitForTimeout(5000);

  // set spectral range
  await page.getByTestId('render-3d-spectral-range-from-input').fill('S1');

  // set rebin values
  await page.getByTestId('render-3d-rebin-xy-input').fill('R1');
  await page.getByTestId('render-3d-rebin-z-input').fill('R2');

  // Expects the 3D rendering widget to be visible.
  await expect(page.getByTestId('render-3d-0-header-title')).toBeVisible();

  // Visualize the cube
  await page.getByRole('button', { name: 'Visualize' }).click();
  test.setTimeout(3040_000);
  await page.waitForTimeout(150_000);
  await page.close();
});
