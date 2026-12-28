import test from "node:test";
import assert from "node:assert/strict";
import { buildSync } from "esbuild";
import { chromium } from "playwright-core";

test("Tranche 1 in Chrome", async (t) => {
  const script = buildSync({
    stdin: {
      loader: "tsx",
      resolveDir: process.cwd(),
      contents: `
import React from "react";
import {createRoot} from "react-dom/client";
import {NavigationShell,CommandPalette,ActionReceipt,EmailVerification,DenseTable} from "./src";
function Demo(){
const [row,set]=React.useState()
const [result,show]=React.useState("Waiting")
return <NavigationShell title="Records" items={[{label:"Books",href:"#books",icon:"B"}]} actions={<CommandPalette commands={["Books","Remove","Drive"].map((label,i)=>({label,id:label,group:"Destinations",disabled:i===1,run:()=>show(label)}))}/>}>
<DenseTable label="Orders" columns={["Order","Qty"]} maxHeight={180} rows={Array.from({length:20},(_,i)=>({id:String(i),label:"Order "+i,cells:[i]}))} expanded={row} onSelect={id=>set(row===id?undefined:id)} details={r=>"Details "+r.id}/>
<ActionReceipt status="approval" traceId="test-42" message={result} actions={<button onClick={()=>show("Reviewed")}>Review</button>}/>
<EmailVerification resendSeconds={1} send={async()=>{}} verify={async(_,code)=>{if(code!=="012345")return "expired";show("Verified");return "verified"}}/>
</NavigationShell>}
createRoot(document.body.appendChild(document.createElement("main"))).render(<Demo/>)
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
    const p = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    p.setDefaultTimeout(3500);
    await p.addScriptTag({ content: script });
    const button = (name: string) =>
      p.getByRole("button", { name, exact: true });
    const press = (key: string) => p.keyboard.press(key);
    const focused = () => p.locator(":focus").textContent();
    await t.test("rail and phone drawer", async () => {
      await button("Collapse navigation").click();
      assert.equal((await p.locator("aside").boundingBox())?.width, 56);
      await p.setViewportSize({ width: 320, height: 568 });
      await button("Menu").click();
      assert.ok(await p.getByRole("link", { name: "Books" }).isVisible());
      await press("Escape");
      assert.equal(await focused(), "Menu");
      assert.ok((await p.locator("header").boundingBox())!.height <= 96);
      await p.setViewportSize({ width: 1440, height: 900 });
    });
    await t.test("sticky header and details", async () => {
      await button("Order 0").focus();
      await press("End");
      await press("Enter");
      await p.getByText("Details 19").waitFor();
      const th = p.getByRole("columnheader").first();
      assert.equal(
        await th.evaluate((n) => getComputedStyle(n).position),
        "sticky",
      );
      await press("Enter");
      await p.getByText("Details 19").waitFor({ state: "hidden" });
    });
    await t.test(
      "command keys skip unavailable commands and restore focus",
      async () => {
        await button("Search actions").focus();
        await press("Control+k");
        await p.getByRole("combobox").fill("zzz");
        await p.getByText("No results").waitFor();
        await press("Escape");
        assert.equal(await focused(), "Search actions");
        await press("Meta+k");
        await press("ArrowDown");
        await press("Enter");
        await p.getByRole("status").getByText(/Drive/).waitFor();
      },
    );
    await t.test("trace and action slot", async () => {
      await p.getByText("Connect trace ID test-42").waitFor();
      await button("Review").click();
      await p.getByText(/Reviewed/).waitFor();
    });
    await t.test("verification errors, resend and leading zero", async () => {
      await p.getByLabel("Email", { exact: true }).fill("test@example.org");
      await button("Send code").click();
      const code = p.getByLabel("Enter the 6-digit code sent to your email");
      await code.fill("123456");
      await button("Verify").click();
      await p.getByRole("alert").waitFor();
      assert.ok(await code.evaluate((n) => n === document.activeElement));
      await button("Resend code").click();
      await code.fill("012345");
      await button("Verify").click();
      await p.getByText(/Verified/).waitFor();
      await button("Change email").click();
      assert.equal(
        await p.getByLabel("Email", { exact: true }).inputValue(),
        "test@example.org",
      );
    });
  } finally {
    await browser.close();
  }
});
