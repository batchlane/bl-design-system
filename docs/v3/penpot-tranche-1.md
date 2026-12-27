# Penpot · Tranche 1

Import [Batchlane Suite](../../brand-assets/suite/tokens.json) locally. Bind dimensions to suite.size, spacing to suite.space and surfaces to suite.light or suite.dark. Use synthetic records.

| Component | Penpot variants and prototype links |
| --- | --- |
| NavigationShell | At 1440 × 900 toggle rail (224) to collapsedRail (56). Keep the 48 px bar with one title and Search actions. Below mobileBelow (768), replace the rail with Menu → SuiteDrawer → Close. At 320 and 390 truncate the title and keep the first record above y=180. |
| DenseTable | Pin the column headers and leading identity. Use 8 px inline padding, 38 px rows and 44 px touch targets. Show 12 records at desktop. Arrow keys move focus. Enter toggles the controlled expanded row via onSelect. On phones compose DenseList with the same expanded ID and details renderer. |
| CommandPalette | Mount once in the shell. Search actions or Ctrl/Cmd+K opens Recent, Destinations, Records and Actions. Show No results for an empty match. Skip unavailable options with arrows. Enter opens the destination or review step. Escape returns focus. |
| ActionReceipt | Show approval, pending, success and error with text and symbols. Pair a readable outcome with the Connect trace ID. Use the actions slot for Review, Open record, Retry or Rollback. Require confirmation for changes and wait for acknowledgment before success. |
| EmailVerification | Email → Send code → Enter the 6-digit code sent to your email → Verify. Show a 30 s resend timer by default. Link invalid, expired and retry states back to the field. Change email preserves the address. The host handles successful verification and navigation. |

Check keyboard order, narrow layouts, RTL and dark mode in Penpot before app adoption. This handoff describes component variants and does not claim live app parity.
