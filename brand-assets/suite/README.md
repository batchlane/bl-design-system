# Batchlane suite

| App | Mark | Wordmark on light surfaces |
| --- | --- | --- |
| BL Books | ![](svg/books.svg) | ![](svg/books-wordmark.svg) |
| BL Networks | ![](svg/networks.svg) | ![](svg/networks-wordmark.svg) |
| BL Workforce | ![](svg/workforce.svg) | ![](svg/workforce-wordmark.svg) |
| BL Drive | ![](svg/drive.svg) | ![](svg/drive-wordmark.svg) |
| Batchlane AI | ![](svg/ai.svg) | ![](svg/ai-wordmark.svg) |
| BL Catalog | ![](svg/catalog.svg) | ![](svg/catalog-wordmark.svg) |

## Penpot

In a new file, open the Tokens panel, import [tokens.json](tokens.json) and enable
the Batchlane Suite set. Choose either the suite.light or suite.dark group for
surface and text colors. Both are available in the same set. Use suite.app for
the icon tiles. Drag the SVGs listed in [manifest.json](manifest.json) onto the
canvas. Paths are relative to this folder. Wordmarks use editable Inter Semi Bold
text with an Arial fallback. Install Inter for consistent metrics.

## React

Update both local packages together. Copy the desired icon to your app's static
assets or omit iconSrc for a small app color indicator.

```tsx
import { SuiteHeader, SuitePanel } from "@bl/ui";

<SuiteHeader app="books" iconSrc="/icons/books.svg">
  <a href="/accounts">Switch account</a>
</SuiteHeader>
<SuitePanel title="Invoice details">
  Payment due in 30 days
</SuitePanel>
```

Both use native details and summary, begin collapsed and stay in document flow.
Use open for an initially expanded section and onToggle to observe changes.
Keep controls inside the body. Existing theme variables supply the surface,
text, border and focus colors with light fallbacks. The title and body scale
with the root font size. The summary has a 44px minimum touch target.

## Maintenance

Edit the app registry and scale in `bl-design-tokens/src/features/suite`,
the primitives in `bl-ui/src/features/suite` and the glyphs in `export.ts`.
Run the export command without --check to regenerate the assets and JSON.
The packages ship source, so the following local checks use temporary tooling
and an ESM smoke build. Run in a fresh bl-ui checkout with Chrome installed.

```sh
npm ci
npm install --no-save typescript@5.9 @types/react@19 @types/react-dom@19 @types/node@20 react-dom@19 esbuild playwright-core tsx
npx tsx ../brand-assets/suite/export.ts --check
npx tsx --test tests/suite/disclosure.test.tsx tests/suite/compact.test.ts
npx tsc --noEmit --strict --jsx react-jsx --moduleResolution bundler --module esnext --target es2020 --typeRoots ./node_modules/@types src/index.ts tests/suite/disclosure.test.tsx tests/suite/compact.test.ts ../brand-assets/suite/export.ts
npx esbuild src/index.ts --bundle --external:react --outfile=node_modules/suite-build.mjs --format=esm
```

## Compact v2 UI

Use CompactAppBar with authorized links and an adjacent action or SuiteDrawer trigger. Supply iconSrc from the manifest for each badge. The last link for a normalized app wins. Pass the working legacy route where needed. Catalog remains outside the switcher. Use svg/networks-wordmark-dark.svg on dark surfaces.

DenseTable takes columns including the row label, followed by one heading per cell. DenseList uses the labels alone. Supply stable row IDs, selected and onSelect. Arrow keys, Home and End move focus. Enter or Space selects. Use empty for loading, denial or retry content. Keep filters mounted in SuiteDrawer.

ActionApprovalCard displays scope and the exact proposed changes as children. The host owns authorization, plan binding, busy state and idempotency. Pass a receipt after completion to replace the controls with a disclosure.
