import test from "node:test";
import assert from "node:assert/strict";
import { buildSync } from "esbuild";
import { chromium } from "playwright-core";

test("compact suite keyboard and legacy links", async () => {
  const script = buildSync({
    stdin: {
      loader: "tsx",
      resolveDir: process.cwd(),
      contents: `
import React from "react";
import {createRoot} from "react-dom/client";
import {CompactAppBar,SuiteDrawer,DenseTable,DenseList,ActionApprovalCard} from "./src";
function Demo(){
const [result,set]=React.useState("");
const props={label:"Orders",rows:["A","B","C"].map(id=>({id,label:id,disabled:id==="B",cells:[1]})),onSelect:set,selected:result};
return <><CompactAppBar collapsed app="crm" links={["bl-networks","bl-crm","crm","catalog"].map(app=>({app,href:"/"+app}))}>
<SuiteDrawer title="Filters"><input/></SuiteDrawer></CompactAppBar>
<DenseTable {...props} columns={["Name","Qty"]}/><DenseList {...props}/>
<ActionApprovalCard scope="Books" onConfirm={()=>set("done")} onCancel={()=>set("cancel")} receipt={result==="done"?result:null}>Approve draft</ActionApprovalCard></>}
createRoot(document.querySelector("main")).render(<Demo/>)
`,
    },
    bundle: true,
    write: false,
  }).outputFiles[0].text;
  const browser = await chromium.launch({
    channel: "chrome",
    args: ["--disable-background-networking"],
  });
  try {
    const page = await browser.newPage({
      viewport: { width: 360, height: 740 },
    });
    page.setDefaultTimeout(3000);
    await page.setContent("<main></main>");
    await page.addScriptTag({ content: script });
    await page.locator("summary").click();
    const link = page.getByRole("link");
    assert.equal(await link.count(), 1);
    assert.equal(await link.getAttribute("href"), "/crm");
    assert.match(await link.innerText(), /BL Networks/);
    await link.press("Escape");
    const filters = page.getByText("Filters", { exact: true }).first();
    await filters.click();
    await page.keyboard.press("Escape");
    await page.waitForSelector("button[aria-haspopup]:focus");
    for (const parent of ["table", "ul"]) {
      const buttons = page.locator(parent + " button");
      assert.equal((await buttons.first().boundingBox())?.height, 44);
      await buttons.first().press("ArrowDown");
      assert.ok(
        await buttons.last().evaluate((el) => el === document.activeElement),
      );
      await page.keyboard.press("Enter");
      await page.waitForSelector(parent + " button[aria-pressed=true]");
    }
    await page.getByText("Confirm").click();
    await page.getByText("Receipt").click();
    assert.equal(await page.getByText("Confirm").count(), 0);
    assert.ok(
      await page.evaluate(
        () => document.documentElement.scrollWidth <= innerWidth,
      ),
    );
    await page.setViewportSize({ width: 1366, height: 768 });
    assert.equal(
      (await page.locator("table button").first().boundingBox())?.height,
      38,
    );
  } finally {
    await browser.close();
  }
});
