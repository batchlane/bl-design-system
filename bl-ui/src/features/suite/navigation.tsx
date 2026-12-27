"use client";
import * as React from "react";
import { suiteTokens as t } from "@bl/design-tokens";
import { SuiteDrawer, control, line, surface } from "./compact";

export function NavigationShell({
  items,
  title,
  actions,
  children,
}: React.PropsWithChildren<{
  items: ReadonlyArray<{
    label: string;
    href: string;
    icon: React.ReactNode;
    current?: boolean;
  }>;
  title: string;
  actions?: React.ReactNode;
}>) {
  const [collapsed, set] = React.useState(false);
  const nav = (small: boolean) => (
    <nav aria-label="Workspace">
      {items.map((item) => (
        <a
          key={item.href}
          href={item.href}
          title={item.label}
          aria-label={item.label}
          aria-current={item.current ? "page" : undefined}
          onClick={(e) => e.currentTarget.closest("dialog")?.close()}
          style={{
            ...line,
            color: "inherit",
            minHeight: t.target,
            justifyContent: small ? "center" : "start",
            paddingInline: t.space.xs,
            fontWeight: item.current ? 600 : 400,
          }}
        >
          <span aria-hidden>{item.icon}</span>
          {!small && item.label}
        </a>
      ))}
    </nav>
  );
  return (
    <div style={{ ...surface, display: "flex" }}>
      <style>{`.bl-mobile-menu{display:none}@media(max-width:${t.mobileBelow - 1}px){.bl-mobile-menu{display:block}.bl-rail{display:none}}`}</style>
      <aside
        className="bl-rail"
        style={{ flexShrink: 0, width: collapsed ? t.collapsedRail : t.rail }}
      >
        <button
          type="button"
          aria-label={collapsed ? "Expand navigation" : "Collapse navigation"}
          aria-expanded={!collapsed}
          style={control}
          onClick={() => set(!collapsed)}
        >
          ☰
        </button>
        {nav(collapsed)}
      </aside>
      <div style={{ minWidth: 0, flex: 1 }}>
        <header style={{ ...line, minHeight: t.bar, flexWrap: "nowrap" }}>
          <div className="bl-mobile-menu">
            <SuiteDrawer title="Menu">{nav(false)}</SuiteDrawer>
          </div>
          <strong
            title={title}
            style={{
              flex: 1,
              whiteSpace: "nowrap",
              overflow: "hidden",
              textOverflow: "ellipsis",
              fontSize: t.font.title,
            }}
          >
            {title}
          </strong>
          {actions}
        </header>
        {children}
      </div>
    </div>
  );
}
