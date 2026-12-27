import * as React from "react";
import { CSS_VAR, suiteApps, suiteColors, suiteTokens, suiteAppId, type SuiteAppInput } from "@bl/design-tokens";

export interface SuitePanelProps extends Omit<React.ComponentPropsWithoutRef<"details">, "title"> {
  title: string;
}

export interface SuiteHeaderProps extends Omit<SuitePanelProps, "title"> {
  app: SuiteAppInput;
  /** URL of the corresponding suite SVG. */
  iconSrc?: string;
}

const { font, space, radius, target } = suiteTokens;
const light = suiteColors("light");
export const color = (key: keyof typeof light) => `var(${CSS_VAR[key]}, ${light[key]})`;

function Disclosure({
  title, app, iconSrc, children, style, ...props
}: SuitePanelProps & Partial<Pick<SuiteHeaderProps, "app" | "iconSrc">>) {
  return (
    <details {...props} style={{
      minWidth: 0,
      background: color("card"),
      color: color("textPrimary"),
      border: `1px solid ${color("border")}`,
      borderRadius: radius,
      fontFamily: `${font.family}, system-ui, sans-serif`,
      fontSize: `${font.body / 16}rem`,
      lineHeight: 1.5,
      overflowWrap: "anywhere",
      ...style,
    }}>
      <summary style={{
        cursor: "pointer",
        minHeight: target,
        boxSizing: "border-box",
        padding: `${space.sm}px ${space.md}px`,
        lineHeight: "28px",
        fontWeight: font.weight,
        fontSize: app ? `${font.title / 16}rem` : "inherit",
        outlineColor: color("accent"),
      }}>
        {iconSrc && (
          <img alt="" src={iconSrc} width={24} height={24}
            style={{ display: "inline-block", verticalAlign: "middle", marginInlineEnd: space.sm }} />
        )}
        {app && !iconSrc && (
          <span aria-hidden="true" style={{
            display: "inline-block", width: space.sm, height: space.sm,
            borderRadius: "50%", background: suiteApps[suiteAppId(app)].accent, marginInlineEnd: space.sm,
          }} />
        )}
        {title}
      </summary>
      <div style={{ padding: `0 ${space.md}px ${space.md}px`, color: color("textSecondary") }}>
        {children}
      </div>
    </details>
  );
}

export function SuitePanel(props: SuitePanelProps) {
  return <Disclosure {...props} />;
}

export function SuiteHeader({ app, ...props }: SuiteHeaderProps) {
  return (
    <header>
      <Disclosure {...props} app={app} title={suiteApps[suiteAppId(app)].name} />
    </header>
  );
}
