"use client";
import * as React from "react";
import {
  suiteAppId,
  suiteApps,
  suiteTokens as t,
  type SuiteAppInput,
} from "@bl/design-tokens";
import { color, SuitePanel } from "./index";

type Link = { app: SuiteAppInput; href: string; iconSrc?: string };
export const surface: React.CSSProperties = {
  fontFamily: t.font.family + ", system-ui, sans-serif",
  fontSize: t.font.body / 16 + "rem",
  color: color("textPrimary"),
  background: color("card"),
  overflowWrap: "anywhere",
  minWidth: 0,
};
export const line: React.CSSProperties = {
  display: "flex",
  alignItems: "center",
  gap: t.space.sm,
  flexWrap: "wrap",
};
export const control: React.CSSProperties = {
  minHeight: t.target,
  minWidth: t.target,
  font: "inherit",
  color: "inherit",
  background: "transparent",
  border: "1px solid " + color("border"),
  borderRadius: t.radius,
  cursor: "pointer",
};

export function SwitcherBadge({
  app,
  iconSrc,
  collapsed,
  current,
}: {
  app: SuiteAppInput;
  iconSrc?: string;
  collapsed?: boolean;
  current?: boolean;
}) {
  const { name, accent } = suiteApps[suiteAppId(app)];
  return (
    <span
      title={name}
      style={{ ...line, minHeight: t.target, justifyContent: "center" }}
    >
      {iconSrc ? (
        <img src={iconSrc} alt="" width={t.badge} height={t.badge} />
      ) : (
        <span
          aria-hidden
          style={{
            width: 8,
            height: 8,
            borderRadius: "50%",
            background: accent,
          }}
        />
      )}
      {collapsed ? (
        <span
          style={{
            position: "absolute",
            clipPath: "inset(50%)",
            width: 1,
            height: 1,
            overflow: "hidden",
          }}
        >
          {name}
        </span>
      ) : (
        name
      )}
      {current && <span aria-hidden>✓</span>}
    </span>
  );
}

export function CompactAppBar({
  app,
  links,
  children,
  collapsed,
}: {
  app: SuiteAppInput;
  links: Link[];
  children?: React.ReactNode;
  collapsed?: boolean;
}) {
  const active = suiteAppId(app);
  const entries = new Map(
    links.map((link) => [suiteAppId(link.app), link] as const),
  );
  entries.delete("catalog");
  return (
    <header style={{ ...surface, ...line, alignItems: "flex-start" }}>
      <details
        style={{ minWidth: t.target, maxWidth: "100%" }}
        onKeyDown={(e) => {
          if (e.key === "Escape") {
            e.currentTarget.open = false;
            e.currentTarget.querySelector("summary")?.focus();
          }
        }}
      >
        <summary
          style={{
            display: "block",
            cursor: "pointer",
            fontWeight: t.font.weight,
            fontSize: t.font.title / 16 + "rem",
          }}
        >
          <SwitcherBadge
            app={active}
            iconSrc={entries.get(active)?.iconSrc}
            collapsed={collapsed}
          />
        </summary>
        <nav aria-label="Switch app">
          {Array.from(entries, ([id, link]) => (
            <a
              key={id}
              href={link.href}
              aria-current={id === active ? "page" : undefined}
              style={{ display: "block", color: "inherit" }}
            >
              <SwitcherBadge {...link} current={id === active} />
            </a>
          ))}
        </nav>
      </details>
      {children}
    </header>
  );
}

export function SuiteDrawer({
  title,
  children,
}: {
  title: string;
  children: React.ReactNode;
}) {
  const dialog = React.useRef<HTMLDialogElement>(null);
  const trigger = React.useRef<HTMLButtonElement>(null);
  const [open, setOpen] = React.useState(false);
  const id = React.useId();
  return (
    <>
      <button
        type="button"
        ref={trigger}
        aria-controls={id}
        aria-expanded={open}
        aria-haspopup="dialog"
        style={control}
        onClick={() => {
          dialog.current?.showModal();
          setOpen(true);
        }}
      >
        {title}
      </button>
      <dialog
        id={id}
        ref={dialog}
        aria-label={title}
        onClose={() => {
          setOpen(false);
          trigger.current?.focus({ preventScroll: true });
        }}
        style={{
          ...surface,
          boxSizing: "border-box",
          margin: 0,
          marginInlineStart: "auto",
          width: t.inspector,
          maxWidth: "100%",
          height: "100dvh",
          maxHeight: "100%",
          border: "1px solid " + color("border"),
          padding: t.space.md,
          overscrollBehavior: "contain",
        }}
      >
        <div style={{ ...line, justifyContent: "space-between" }}>
          <strong>{title}</strong>
          <button
            type="button"
            style={control}
            onClick={() => dialog.current?.close()}
          >
            Close
          </button>
        </div>
        {children}
      </dialog>
    </>
  );
}

export type DenseRow = {
  id: string;
  label: string;
  cells?: React.ReactNode[];
  disabled?: boolean;
};
type Rows = {
  label: string;
  rows: DenseRow[];
  selected?: string;
  onSelect: (id: string) => void;
  expanded?: string;
  details?: (row: DenseRow) => React.ReactNode;
  empty?: React.ReactNode;
};
function move(e: React.KeyboardEvent<HTMLElement>) {
  if (
    !(e.target instanceof HTMLButtonElement) ||
    !e.target.hasAttribute("data-row")
  )
    return;
  const items = Array.from(
    e.currentTarget.querySelectorAll<HTMLButtonElement>(
      "button[data-row]:enabled",
    ),
  );
  const i = items.indexOf(e.target);
  const next: Record<string, number> = {
    ArrowDown: i + 1,
    ArrowUp: i - 1,
    Home: 0,
    End: items.length - 1,
  };
  if (Object.hasOwnProperty.call(next, e.key)) {
    e.preventDefault();
    items[next[e.key]]?.focus();
  }
}
function rowButton(row: DenseRow, props: Rows) {
  return (
    <button
      type="button"
      data-row=""
      disabled={row.disabled}
      aria-pressed={props.selected === row.id}
      aria-expanded={props.details ? props.expanded === row.id : undefined}
      onClick={() => props.onSelect(row.id)}
      style={{
        ...control,
        minHeight: "var(--bl-row-height, " + t.row + "px)",
        width: "100%",
        textAlign: "start",
        paddingInline: t.space.sm,
        border: 0,
        borderRadius: 0,
        fontWeight: props.selected === row.id ? t.font.weight : 400,
        boxShadow:
          props.selected === row.id
            ? "inset 3px 0 " + color("accent")
            : undefined,
        cursor: row.disabled ? "default" : "pointer",
      }}
    >
      {row.label}
    </button>
  );
}
function DenseSurface({
  children,
  maxHeight,
}: React.PropsWithChildren<{ maxHeight?: React.CSSProperties["maxHeight"] }>) {
  return (
    <div
      className="bl-dense"
      onKeyDown={move}
      style={{
        ...surface,
        maxHeight,
        scrollPaddingTop: t.target,
        overflowX: "auto",
      }}
    >
      <style>{`@media(any-pointer:coarse),(max-width:${t.mobileBelow - 1}px){.bl-dense{--bl-row-height:${t.target}px}}.bl-dense button[data-row]:focus-visible{outline:2px solid currentColor;outline-offset:-2px}`}</style>
      {children}
    </div>
  );
}
export function DenseList(props: Rows) {
  return (
    <DenseSurface>
      <ul
        aria-label={props.label}
        style={{ listStyle: "none", padding: 0, margin: 0 }}
      >
        {props.rows.map((row) => (
          <li key={row.id}>
            {rowButton(row, props)}
            {props.expanded === row.id && props.details?.(row)}
          </li>
        ))}
      </ul>
      {!props.rows.length && (props.empty ?? "No records")}
    </DenseSurface>
  );
}
export function DenseTable(
  props: Rows & {
    columns: string[];
    maxHeight?: React.CSSProperties["maxHeight"];
  },
) {
  const pinned: React.CSSProperties = {
    position: "sticky",
    insetInlineStart: 0,
    background: color("card"),
    textAlign: "start",
    fontWeight: "normal",
    padding: 0,
  };
  return (
    <DenseSurface maxHeight={props.maxHeight ?? "70vh"}>
      <table
        aria-label={props.label}
        style={{
          width: "100%",
          borderSpacing: 0,
          fontVariantNumeric: "tabular-nums",
        }}
      >
        <thead>
          <tr>
            {props.columns.map((name, i) => (
              <th
                key={name}
                scope="col"
                style={{
                  ...pinned,
                  insetInlineStart: i ? undefined : 0,
                  top: 0,
                  zIndex: i ? 1 : 2,
                  textAlign: i ? "end" : "start",
                  paddingInline: t.space.sm,
                  height: t.row,
                  fontWeight: t.font.weight,
                }}
              >
                {name}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {props.rows.map((row) => (
            <React.Fragment key={row.id}>
              <tr>
                <th scope="row" style={pinned}>
                  {rowButton(row, props)}
                </th>
                {row.cells?.map((cell, i) => (
                  <td
                    key={i}
                    style={{ textAlign: "end", paddingInline: t.space.sm }}
                  >
                    {cell}
                  </td>
                ))}
              </tr>
              {props.details && props.expanded === row.id && (
                <tr>
                  <td
                    colSpan={props.columns.length}
                    style={{ padding: t.space.sm }}
                  >
                    {props.details(row)}
                  </td>
                </tr>
              )}
            </React.Fragment>
          ))}
        </tbody>
      </table>
      {!props.rows.length && (props.empty ?? "No records")}
    </DenseSurface>
  );
}

export function ActionApprovalCard({
  scope,
  children,
  onConfirm,
  onCancel,
  busy = false,
  receipt,
}: {
  scope: string;
  children: React.ReactNode;
  onConfirm: () => void;
  onCancel: () => void;
  busy?: boolean;
  receipt?: React.ReactNode;
}) {
  return (
    <section
      aria-label="Batchlane AI"
      aria-busy={busy}
      style={{
        ...surface,
        padding: t.space.sm,
        borderRadius: t.radius,
        border: "1px solid " + color("border"),
      }}
    >
      <strong>{scope}</strong>
      <div>{children}</div>
      {receipt != null ? (
        <SuitePanel title="Receipt">{receipt}</SuitePanel>
      ) : (
        <div style={line}>
          <button
            type="button"
            style={control}
            disabled={busy}
            onClick={onConfirm}
          >
            Confirm
          </button>
          <button
            type="button"
            style={control}
            disabled={busy}
            onClick={onCancel}
          >
            Cancel
          </button>
        </div>
      )}
    </section>
  );
}
