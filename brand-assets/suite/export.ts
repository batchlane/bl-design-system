import { readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { suiteApps, suiteColors, suiteTokens, type SuiteApp } from "../../bl-design-tokens/src/features/suite";

const glyphs: Record<SuiteApp, string> = {
  books: '<path d="M21 46h23V15H21a5 5 0 0 0-5 5v24a5 5 0 0 1 5-5h23M25 16v22M32 24h5"/>',
  networks: '<path d="M18 22H46L32 44Z"/><g fill="#fff" stroke="none"><circle cx="18" cy="22" r="5"/><circle cx="46" cy="22" r="5"/><circle cx="32" cy="44" r="5"/></g>',
  workforce: '<circle cx="32" cy="25" r="6"/><path d="M21 46a11 11 0 0 1 22 0M16 22a5 5 0 0 1 0 10M11 42q1-6 7-6M48 22a5 5 0 0 0 0 10M53 42q-1-6-7-6"/>',
  drive: '<path d="M14 43V20a3 3 0 0 1 3-3h10l5 6h15a3 3 0 0 1 3 3v17a3 3 0 0 1-3 3H17a3 3 0 0 1-3-3ZM14 29h36"/>',
  ai: '<path d="M29 15Q31 32 46 34Q31 36 29 51Q27 36 12 34Q27 32 29 15ZM46 13v12M40 19h12"/>',
  catalog: '<rect x="15" y="15" width="13" height="13" rx="3"/><rect x="15" y="36" width="13" height="13" rx="3"/><rect x="36" y="36" width="13" height="13" rx="3"/><path d="M36 21.5h13M42.5 15v13"/>',
};

function emit(file: string, data: unknown) {
  const path = join(__dirname, file);
  const content = (typeof data === "string" ? data : JSON.stringify(data, null, 2)) + "\n";
  if (process.argv.includes("--check")) {
    if (readFileSync(path, "utf8").replace(/\r\n/g, "\n") !== content) throw Error(`Stale ${file}`);
  } else {
    writeFileSync(path, content);
  }
}

const apps = (Object.keys(suiteApps) as SuiteApp[]).map(id => {
  const { name, accent } = suiteApps[id];
  const icon = `svg/${id}.svg`;
  const wordmark = `svg/${id}-wordmark.svg`;
  const tile = `<rect width="64" height="64" rx="16" fill="${accent}"/>
  <g fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round" stroke-width="4">${glyphs[id]}</g>`;
  function svg(width: number, label = "") {
    return `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="64" viewBox="0 0 ${width} 64" role="img" aria-label="${name}">
  <title>${name}</title>
  ${tile}${label}
</svg>`;
  }
  emit(icon, svg(64));
  const lockup = (mode: "light" | "dark") => svg(320, `
  <text x="80" y="42" font-family="Inter, Arial, sans-serif" font-size="28" font-weight="600" fill="${suiteColors(mode).textPrimary}">${name}</text>`);
  emit(wordmark, lockup("light"));
  if (id === "networks") {
    emit("svg/networks-wordmark-dark.svg", lockup("dark"));
    emit("svg/crm.svg", svg(64));
    emit("svg/crm-wordmark.svg", lockup("light"));
  }
  return { id, name, icon, wordmark };
});
emit("manifest.json", { apps });

function group(values: Record<string, string | number>, type: string) {
  return Object.fromEntries(Object.entries(values).map(([key, value]) =>
    [key, { $type: type, $value: type === "dimension" ? `${value}px` : value }]
  ));
}

const { font, space, radius, target } = suiteTokens;
emit("tokens.json", {
  "Batchlane Suite": {
    suite: {
      light: group(suiteColors("light"), "color"),
      dark: group(suiteColors("dark"), "color"),
      app: group(Object.fromEntries(apps.map(({ id }) => [id, suiteApps[id].accent])), "color"),
      space: group(space, "dimension"),
      size: group({ radius, target, row: suiteTokens.row, inspector: suiteTokens.inspector, badge: suiteTokens.badge, body: font.body, title: font.title }, "dimension"),
      family: { $type: "fontFamilies", $value: font.family },
      weight: { $type: "fontWeights", $value: String(font.weight) },
    },
  },
});
