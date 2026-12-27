"use client";
import * as React from "react";
import { control, surface } from "./compact";
import { suiteTokens as t } from "@bl/design-tokens";

const groups = ["Recent", "Destinations", "Records", "Actions"] as const;
export type SuiteCommand = {
  id: string;
  label: string;
  group: (typeof groups)[number];
  disabled?: boolean;
  run: () => void;
};

export function useCommandShortcut(open: () => void) {
  React.useEffect(() => {
    function handle(e: KeyboardEvent) {
      if (
        e.defaultPrevented ||
        e.isComposing ||
        e.altKey ||
        e.shiftKey ||
        !(e.ctrlKey || e.metaKey) ||
        e.key.toLowerCase() !== "k" ||
        document.querySelector("dialog[open]")
      )
        return;
      e.preventDefault();
      if (!e.repeat) open();
    }
    window.addEventListener("keydown", handle);
    return () => window.removeEventListener("keydown", handle);
  }, [open]);
}

export function CommandPalette({
  commands,
}: {
  commands: readonly SuiteCommand[];
}) {
  const dialog = React.useRef<HTMLDialogElement>(null);
  const input = React.useRef<HTMLInputElement>(null);
  const [query, set] = React.useState("");
  const [index, select] = React.useState(0);
  const id = React.useId();
  function open() {
    set("");
    select(0);
    dialog.current?.showModal();
    input.current?.focus();
  }
  useCommandShortcut(open);
  const results = groups.flatMap((group) =>
    commands.filter(
      (c) =>
        c.group === group &&
        c.label.toLowerCase().includes(query.trim().toLowerCase()),
    ),
  );
  const enabled = results.filter((c) => !c.disabled);
  const current = enabled[index] ?? enabled[0];
  function run(c: SuiteCommand) {
    if (!c.disabled) {
      dialog.current?.close();
      c.run();
    }
  }
  React.useEffect(() => {
    if (dialog.current?.open)
      dialog.current
        .querySelector('[aria-selected="true"]')
        ?.scrollIntoView({ block: "nearest" });
  }, [current, query]);
  return (
    <>
      <button
        type="button"
        style={control}
        aria-keyshortcuts="Control+k Meta+k"
        onClick={open}
      >
        Search actions
      </button>
      <dialog
        ref={dialog}
        aria-label="Commands"
        style={{
          ...surface,
          width: 480,
          maxWidth: "90vw",
          boxSizing: "border-box",
          borderRadius: t.radius,
        }}
      >
        <button
          type="button"
          style={control}
          onClick={() => dialog.current?.close()}
        >
          Close
        </button>
        <input
          ref={input}
          role="combobox"
          aria-label="Search commands"
          aria-expanded="true"
          aria-controls={id}
          aria-activedescendant={
            current ? id + results.indexOf(current) : undefined
          }
          style={{ ...control, width: "100%", boxSizing: "border-box" }}
          value={query}
          onChange={(e) => {
            set(e.target.value);
            select(0);
          }}
          onKeyDown={(e) => {
            if (e.nativeEvent.isComposing || !current) return;
            if (e.key === "Enter") {
              e.preventDefault();
              run(current);
            }
            if (e.key === "ArrowDown" || e.key === "ArrowUp") {
              e.preventDefault();
              select(
                (enabled.indexOf(current) +
                  (e.key === "ArrowDown" ? 1 : -1) +
                  enabled.length) %
                  enabled.length,
              );
            }
          }}
        />
        <div
          role="listbox"
          aria-label="Results"
          id={id}
          style={{ maxHeight: "50dvh", overflow: "auto" }}
        >
          {results.map((c, i) => (
            <React.Fragment key={c.id}>
              {results[i - 1]?.group !== c.group && (
                <strong role="presentation">{c.group}</strong>
              )}
              <div
                role="option"
                id={id + i}
                aria-disabled={!!c.disabled}
                aria-selected={current === c}
                style={{
                  padding: t.space.md,
                  cursor: c.disabled ? "default" : "pointer",
                  outline: current === c ? "2px solid currentColor" : undefined,
                  outlineOffset: -2,
                }}
                onMouseDown={(e) => e.preventDefault()}
                onClick={() => run(c)}
              >
                {c.label}
                {c.disabled && " · Unavailable"}
              </div>
            </React.Fragment>
          ))}
        </div>
        {!results.length && <p role="status">No results</p>}
      </dialog>
    </>
  );
}
