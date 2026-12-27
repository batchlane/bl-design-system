# Batchlane Business Suite v2 · Phase 1 Penpot plan

Design the first useful action on each screen before adding secondary controls. Use Penpot on local dev/staging with synthetic records only. This plan proposes design work. It changes no app, asset or service.

## Starting point and local readiness

Merged main at `f34e811` supplies the [suite registry](../../bl-design-tokens/src/features/suite/index.ts), [disclosures](../../bl-ui/src/features/suite/index.tsx) and [Penpot manifest](../../brand-assets/suite/manifest.json). The manifest has six mark/wordmark pairs. Keep Catalog available to existing consumers outside the five-app switcher.

On Batchlane-Uae, Node 26 and npm 11 are present. Docker listed no Penpot images or containers. No listeners appeared on 4400, 4401 or 9001. The configured connector targets hosted Penpot and this session exposes no Penpot tools. Local file access remains unverified.

1. Confirm a self-hosted local Penpot workspace and Inter Semi Bold are available. Use the [local MCP instructions](../penpot-mcp-setup.md#local-penpot-mcp-server) with the documented Node 22 environment and a locally available package. Keep the seat profile on loopback only. Skip hosted sign-in.
2. Connect the plugin at `localhost:4400/manifest.json` to the local bridge at `localhost:4401/mcp`. In a fresh session compare the read-only page list with the open test file. A running bridge alone does not establish file access.
3. Create **Batchlane Suite v2**. On **00 Foundations**, import [tokens.json](../../brand-assets/suite/tokens.json), enable Batchlane Suite and place the manifest SVGs on a reference board. Check editable text, light/dark surfaces and app colours before building instances.

## 01 Brand · BL Networks

Replace both legacy labels (`BL CRM` and `Batchlane CRM`) with **BL Networks** across all five apps. Only BATCHLANE, Batchlane and BL are valid brand forms. Reject the camel-case spelling and exclude the city name spelled D-u-b-a-i from all Batchlane copy.

| Deliverable | Penpot specification |
| --- | --- |
| Icon | Replace the person and speech bubble with three linked white nodes at (18,22), (46,22), (32,44). Use radius 5, round 4px connectors behind nodes and the existing 64px tile with 16px corners. Inspect at 16, 24 and 64px. |
| Accent | Carry forward #2855B6 for the tile and app indicator. Use theme text on surrounding surfaces. Keep status and focus independent of app colour. |
| Wordmark | Export `networks.svg` and `networks-wordmark.svg`. Keep the 320 × 64 lockup, editable Inter 600 at 28px, x=80 and baseline y=42. Pair light and dark previews with their respective primary text colours. Set SVG title and accessible name to BL Networks. |
| Switcher badge | Use the 24px mark beside BL Networks in a 44px minimum row. Show a check for current app. In collapsed navigation retain the full accessible name and tooltip. Use the existing 8px indicator fallback with text. |

Update the registry and [exporter](../../brand-assets/suite/export.ts) together in implementation. Map legacy `crm` callers to one Networks entry at the UI boundary. Keep stored IDs, routes and integrations compatible. Regenerate tokens, manifest and SVGs, then run the [export and disclosure checks](../../brand-assets/suite/README.md#maintenance). Verify one switcher entry and successful old-link resolution.

Audit navigation, sign-in, window titles, favicons, install manifests, notifications, localised strings, help, exports, screenshots, Drive pickers and AI action/receipt labels. Search case-insensitively for both legacy names and inspect bare CRM hits. Require zero visible matches, including alt text and imported Penpot layers.

## 02 Components

Bind Inter 14 body and 16/600 titles, spacing 4/8/12/16/24 and radius 12 to suite tokens. Use suite.light and suite.dark for page, card, border and text. Build one compact top row with adjacent primary action. Keep controls outside the summary. Mirror SuiteHeader and SuitePanel as in-flow native disclosures, closed by default with 44px minimum summaries. Put optional metrics and guidance inside them. Avoid stacked title bars, welcome banners and permanent KPI strips.

Make reusable instances for switcher, toolbar, data row, stage card, inspector, file drawer, composer, action card and receipt step. Show default, focus, selected and disabled controls plus loading, empty, denied and retry states for each data surface. Reuse the inspector slot for the file drawer. At narrow widths open one full-width sheet and restore focus and scroll on close.

## 03–07 Wireframes and v1 comparison

The baselines below come from local committed screen source. Dimensions are proposed review targets. Capture rendered pairs on page **08 Review** before approval.

| Penpot page and priority | v1 evidence | v2 default frame and linked prototype |
| --- | --- | --- |
| 03 BL Books · desktop first | BL-BOOKS @ 8944fef, `apps/web/src/features/books/Workspace.tsx` uses a 28px heading and Refresh above Desk. | Use Zoho Books list structure and TallyPrime keyboard speed. Put ledger search, Refresh and New invoice on one line above aligned amount columns. Open voucher entry, tab through lines, validate totals inline and save back to the selected row. |
| 04 BL Drive · desktop first | batchlane-drive @ e88def7, `desktop/Workspace.tsx` separates lock and upload actions. `src/features/workspace/Explorer.tsx` has tabs and an item aside. | Use Dropbox-style folder clarity. Show tree, breadcrumb with Upload, file list and optional preview. From each sibling app open the same file drawer, search, preview and attach. Return to the untouched draft on cancel or denied access. |
| 05 BL Networks · web first | batchlane-crm @ e1e74dc, `apps/web/src/features/crm/Workspace.tsx` combines view navigation, editor, board and padded record cards. | Use an Attio-style compact table with pinned name, owner and next activity. Select a row for a 360px side panel. Toggle to Pipedrive-style stage columns, move a deal by drag or menu and preserve filters on return. |
| 06 BL Workforce · web first | batchlane-workforce @ d1e6a2a, `apps/web/src/features/workforce/Workspace.tsx` uses a responsive grid nav and disclosure sections. | Keep the rail and split Identity and Work into tabs following Rippling/Keka patterns. Open a person, inspect role and access, then follow assigned work into a stage board. Show owner, due date and blocked reason with a keyboard move command. |
| 07 Batchlane AI · web and mobile first | batchlane-ai @ 25c9783, `src/features/chat/Workspace.tsx` has a history aside, empty-state branding and Editor. | Use a ChatGPT-style conversation with collapsible history and a bottom composer above the phone keyboard. Preview an inline action card with scope, Confirm and Cancel. Expand a receipt timeline showing Networks deal → Books draft → Drive file, with time, result and record link per step. Retry only the failed step. |

## 08 Review · compactness gate

- [ ] Pair the same local fixture, view, zoom and disclosure state at 1440 × 900 and 1280 × 720. Add 390 × 844 for web flows and test AI with the keyboard open and closed.
- [ ] Record v1 and v2 top-edge offset to first usable content, complete visible rows/cards and actions to finish each flow. Pass when content starts no lower, counts do not fall and action counts do not rise. Target one 44px summary plus at most one 44px toolbar before the list. Record exceptions for review.
- [ ] Count ledger lines, filenames, deals and people separately. Compare board cards per lane. For AI compare visible conversation height and verify the latest reply and Send stay reachable.
- [ ] Check long names, dark mode, keyboard focus, 200% zoom and 44px touch targets. Allow wrapping at zoom. Reject clipped actions, page-wide overflow, overlay stacks and banners that push work down.
- [ ] Attach paired local captures, measurements and failed-state frames to each flow. Have each app owner verify the prototype and naming audit before handing off component variants and export paths.
