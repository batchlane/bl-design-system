import { themeColors, type ThemeMode } from "../../colors";

export const suiteApps = {
  books: { name: "BL Books", accent: "#08745F" },
  networks: { name: "BL Networks", accent: "#2855B6" },
  workforce: { name: "BL Workforce", accent: "#994812" },
  drive: { name: "BL Drive", accent: "#086781" },
  ai: { name: "Batchlane AI", accent: "#6742B5" },
  catalog: { name: "BL Catalog", accent: "#AB3857" },
} as const;

export type SuiteApp = keyof typeof suiteApps;

export type SuiteAppInput = SuiteApp | "crm" | "bl-crm" | "bl-networks";

export function suiteAppId(app: SuiteAppInput): SuiteApp {
  return app === "crm" || app === "bl-crm" || app === "bl-networks" ? "networks" : app;
}

export const suiteTokens = {
  font: { family: "Inter", body: 14, title: 16, weight: 600 },
  space: { xs: 4, sm: 8, md: 12, lg: 16, xl: 24 },
  radius: 12,
  target: 44,
  bar: 48,
  rail: 224,
  collapsedRail: 56,
  mobileBelow: 768,
  row: 38,
  inspector: 360,
  badge: 24,
} as const;

export function suiteColors(mode: ThemeMode) {
  const { page, card, border, textPrimary, textSecondary, accent } = themeColors[mode];
  return { page, card, border, textPrimary, textSecondary, accent };
}
