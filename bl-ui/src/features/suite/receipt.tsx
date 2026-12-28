import * as React from "react";
import { suiteTokens as t } from "@bl/design-tokens";
import { line, surface } from "./compact";
import { color } from "./index";

const states = {
  approval: "? Needs approval",
  pending: "… Pending",
  success: "✓ Completed",
  error: "! Failed",
};
export function ActionReceipt({
  status,
  message,
  traceId,
  actions,
}: {
  status: keyof typeof states;
  message: string;
  traceId: string;
  actions?: React.ReactNode;
}) {
  return (
    <section
      aria-label="AI action receipt"
      style={{
        ...surface,
        ...line,
        padding: t.space.sm,
        borderRadius: t.radius,
        border: "1px solid " + color("border"),
      }}
    >
      <span role="status">
        <strong>{states[status]}</strong> · {message}
      </span>
      <small>Connect trace ID {traceId}</small>
      {actions}
    </section>
  );
}
