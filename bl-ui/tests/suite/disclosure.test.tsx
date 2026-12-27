import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { join } from "node:path";
import test from "node:test";
import * as React from "react";
import { renderToStaticMarkup } from "react-dom/server";
import { chromium } from "playwright-core";
import { suiteApps, suiteTokens, type SuiteApp } from "@bl/design-tokens";
import { SuiteHeader, SuitePanel } from "../../src";

const root = join(__dirname, "../../../brand-assets/suite");
const { apps } = JSON.parse(readFileSync(join(root, "manifest.json"), "utf8")) as {
  apps: { id: SuiteApp; name: string; icon: string; wordmark: string }[];
};

test("manifest covers the six suite apps and their standalone artwork", () => {
  assert.deepEqual(apps.map(a => a.id), ["books", "networks", "workforce", "drive", "ai", "catalog"]);
  for (const { id, name, icon, wordmark } of apps) {
    assert.equal(name, suiteApps[id].name);
    for (const file of [icon, wordmark]) {
      const svg = readFileSync(join(root, file), "utf8");
      assert.ok(svg.includes(`<title>${name}</title>`));
      assert.ok(svg.includes(suiteApps[id].accent));
    }
  }
});

test("compact disclosures work with keyboard, touch and long content", async () => {
  const browser = await chromium.launch({ channel: "chrome" });
  try {
    const page = await browser.newPage({ viewport: { width: 375, height: 812 }, hasTouch: true });
    const data = (file: string) =>
      "data:image/svg+xml;base64," + readFileSync(join(root, file)).toString("base64");
    await page.setContent(renderToStaticMarkup(
      <main>
        {apps.map(({ id, icon }) => (
          <SuiteHeader key={id} app={id} iconSrc={data(icon)}>Account</SuiteHeader>
        ))}
        <SuitePanel title="Activity">{"W".repeat(120)}</SuitePanel>
        {apps.map(({ wordmark, name }) => <img key={name} src={data(wordmark)} alt={name} />)}
      </main>
    ));
    await page.evaluate(() => Promise.all(Array.from(document.images, img => img.decode())));
    const summaries = page.locator("summary");
    assert.equal(await summaries.count(), 7);
    for (const summary of await summaries.all()) {
      const content = summary.locator("..").locator("div");
      assert.equal(await content.isVisible(), false);
      const box = await summary.boundingBox();
      assert.ok(box && box.height >= suiteTokens.target && box.height <= 52);
      await page.keyboard.press("Tab");
      assert.ok(await summary.evaluate(el => el.matches(":focus-visible")));
      await page.keyboard.press("Enter");
      assert.ok(await content.isVisible());
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 375);
      await page.keyboard.press("Space");
      assert.equal(await content.isVisible(), false);
    }
    await summaries.first().tap();
    assert.equal(await page.locator("details[open]").count(), 1);
  } finally {
    await browser.close();
  }
});
