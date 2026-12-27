# Batchlane v3 UX audit and Penpot build plan

**First decision** — standardize sign-in before redesigning the shell. All five local entry screens fit a phone. All five ask for a password. Keep the short form and spend the next design pass on verification, keyboard navigation and the space left for actual records.

## Evidence and scorecard

On 2026-12-27, opened each root on localhost on Batchlane-Uae in fresh Edge contexts at 1440 x 844 and 390 x 844 CSS pixels. Allowed only same-origin GETs, submitted nothing and used no saved session. No page overflowed horizontally. No giant fixed banner or raw configuration field appeared. The first step showed Batchlane email, Password and Sign in everywhere. No six-digit prompt appeared on entry. A subsequent challenge, authenticated layouts, keyboard behavior and data operations remain unverified.

Each live point requires one of four checks at both widths — correct visible identity, form entirely above the fold without horizontal scrolling, primary button at least 44 px tall, email-code entry path visible without requiring a password. These scores cover entry only. Measurements below give phone submit top / height in px. Platform recommendations draw on separate local source review.

| App and port | Entry | Keep | Friction and next design test |
| --- | --- | --- | --- |
| BL Books 3005 | 3/4 · 329 / 44 | Clear product heading and labeled fields. Keep the voucher register as a direct destination. | Lowest submit position, 48 px before the heading. Trim the gap. On desktop open a voucher and return to the same row without tabbing through overview and approval cards. |
| BL Networks 3006 | 2/4 · 307 / 43 | Correct name in a 36 px header. Preserve board/list choice and linked timeline. | Submit misses the suite target by 1 px. On web, keep filters and board position while editing a contact. Collapse the timeline into a contextual panel. |
| BL Workforce 3007 | 2/4 · 294 / 40 | Phone top inset drops from 32 to 16. Keep dashboard to team navigation. | Refresh appears before sign-in as an 18 px high button. Remove it from entry. Give the web team queue a labeled return control and open only the selected request. |
| BL Drive 3008 | 3/4 · 314 / 44 | Clear identity and full-height action. Preserve list/grid and versions. | A 49 px header does the same job as the smaller Networks header. Standardize it. On desktop keep versions, references and sharing behind one inspector so the file list stays usable. |
| Batchlane AI 3009 | 3/4 · 281 / 44 | Shortest route to submit. Keep explicit review and open-record actions. | Sparse entry gives no guidance about verification. Draft copying can expose serialized data and record links can include IDs. Show a human-readable outcome in the thread on web and phone. |

### What the reviewer could corroborate

Local source snapshots below inform design risks, not claims about signed-in rendering. Initial preview scripts also contained the timeline, dashboard return, grid toggle and draft-copy labels respectively for ports 3006 through 3009. Books register content was not corroborated in its initial scripts. A missing string cannot rule out a later loaded screen.

- Books 5e4e47d — apps/web/src/features/books/Workspace.tsx mounts Register and padded overview, draft and approval cards. Make the latter three optional.
- Networks 2d80e66 — apps/web/src/features/crm/Workspace.tsx combines Directory, Dashboard, Editor, Board and linked history. Avoid simultaneous editing and history columns at tablet width.
- Workforce 43ff165 — apps/web/src/features/workforce/Workspace.tsx separates Dashboard and team tabs. Preserve tab and scroll on return.
- Drive b54f7c4 — src/features/workspace/Explorer.tsx offers grid switching and multiple detail sections. Keep one selected file as the navigation anchor.
- AI 5ec6e33 — src/features/chat/Workspace.tsx includes Confirm, reject, JSON draft copying and destination links. Separate the proposal from the result.

## Shared library decisions

Start from design-system 7a4df2f. Reuse the [suite registry](../../bl-design-tokens/src/features/suite/index.ts), [compact controls](../../bl-ui/src/features/suite/compact.tsx), [disclosures](../../bl-ui/src/features/suite/index.tsx) and [v2 plan](../v2/penpot-v2-design-plan.md). Import the [Penpot tokens](../../brand-assets/suite/tokens.json) and [marks](../../brand-assets/suite/manifest.json) into a local Penpot file with synthetic data. Keep BL Catalog outside the five-app switcher.

- **Foundation** — Inter 14 body, 16/600 title, 4/8/12/16/24 spacing, radius 12, 24 badge inside a 44 target. Bind light/dark page, card, border, primary and secondary text to suiteColors. Retain suiteApps accents. Add semantic focus, pending, success and error aliases with icons and text. Test 4.5:1 body contrast and 3:1 focus contrast in both modes.
- **Desktop** — CompactAppBar at 48, collapsible 224 to 56 navigation, breadcrumb and one primary action. DenseTable with 38 px pointer rows, sticky columns for identity and right-aligned tabular amounts in Books. Show at least 12 records at 1440 x 900. Toggle a 360 inspector without losing selection. Drive defaults to list with path navigation and multi-select.
- **Web and touch** — below 1024 move inspector to SuiteDrawer. Below 768 use DenseList with 44 minimum targets, one summary line plus optional metadata and a filter count. SwitcherBadge opens app navigation. Keep only one drawer open. Restore focus on close. At 390 x 844 cap persistent top controls at 96 px combined, show the first record by y=180 and keep summaries collapsed. At 320 x 568 wrap labels and move extra actions into More. Never pin a promotional or summary banner.
- **Commands** — visible Search actions button and Ctrl/Cmd+K open one palette grouped by destinations, records and allowed actions. Include recent items, no results and unavailable states. Arrow keys move, Enter opens, Escape returns focus. In Books and Drive use / to focus search outside editors, arrows to select, Enter for details and Space for selection in Drive. Preserve text editing shortcuts. Require separate confirmation for consequential actions.
- **Auth** — one shared email field and Send code, then “Enter the 6-digit code sent to your email” verbatim. Use one labeled numeric-text field with paste, leading zeros and one-time-code autofill. Include Verify, Change email, resend countdown, invalid, expired and retry states. Announce errors inline and return focus to the field. No server addresses, IDs, tokens or diagnostic payloads. Confirm backend support separately.
- **AI** — one readable thread, history drawer and growing composer above the keyboard. Collapse suggestions after the first message. Adapt ActionApprovalCard for proposed change, affected record, Review and Reject. After confirmation show pending, then a compact inline receipt such as “Invoice saved · Open invoice”. On failure show “Invoice not saved” with details and a safe next step. Never show success before acknowledgment. Keep the latest result visible with the keyboard open.
- **Copy** — only BATCHLANE, Batchlane and BL. No internal capital L in the full name. Always BL Networks, never a legacy product alias. Use UAE or Middle East and omit city names from product copy.

## Penpot production order and effort

One designer, active working hours, existing local Penpot access and reusable assets, one consolidated review. Each listed screen at each stated size is one board. Variants live on component sheets.

| Page | Boards and reusable components | Hours |
| --- | --- | ---: |
| 00 Foundations | 2 sheets, light and dark with type, color, spacing, marks and focus samples | 3–4 |
| 01 Shell | 4 boards, expanded desktop 1440, collapsed web 1024, drawer 390, palette 1440. Build bar, rail, switcher, palette results, disclosure, table, list and inspector variants | 8–11 |
| 02 Access | Email and code at 1440 and 390, 4 boards. Field, countdown, error and button states | 4–6 |
| 03 BL Books | Register, voucher inspector and approval queue at 1440, 3 boards. Amount cell and approval row | 5–7 |
| 04 BL Networks | Directory, board and timeline at 1280, 3 boards. Filter chips and contact card | 4–6 |
| 05 BL Workforce | Dashboard, team queue and request detail at 1280, 3 boards. Status row and decision panel | 4–6 |
| 06 BL Drive | File list, grid and version inspector at 1440, 3 boards. Path, selection toolbar and version row | 5–7 |
| 07 Batchlane AI | Empty chat, proposal and receipt at 1440 and 390, 6 boards. Composer, approval and result variants | 7–10 |
| 08 BL Catalog | Mobile-first browse and item detail at 390, 2 boards. Product tile and quantity stepper. Planning only, outside live sample | 3–4 |
| 09 Review | Link flows, annotate behavior, stress-test, revise and hand off | 5–7 |

**Total 48–68 working hours** for 30 boards including two foundation sheets. Start with pages 00–02 (15–21 hours). Validate the shared patterns in Books and AI before applying them to the remaining apps.

**Done for design** means every listed board uses linked components, each app has a clickable primary path and return, and shared variants cover loading, empty, error, focus and disabled states. Review long English and Arabic RTL labels, dark surfaces, keyboard order, phone keyboard clearance and the density budgets above. Record exceptions and Penpot board links in handoff. Before claiming live parity, repeat the five tasks with authorized local test sessions and record viewport, first useful row, focus return and actual verification flow.

**Excluded** — this draft creates no Penpot assets. The estimate excludes workspace installation, authentication services, implementation, live signed-in QA, exhaustive breakpoint permutations, full Catalog audit, native builds, deployment and further review cycles.
