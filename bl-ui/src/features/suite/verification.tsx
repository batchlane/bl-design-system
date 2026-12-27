"use client";
import * as React from "react";
import { control, line, surface } from "./compact";
const errors = {
  invalid: "Check the six digits and try again.",
  expired: "This code expired. Request a new code.",
  retry: "Something went wrong. Please try again.",
};
export function EmailVerification({
  send,
  verify,
  resendSeconds = 30,
}: {
  send: (email: string) => Promise<void>;
  verify: (
    email: string,
    code: string,
  ) => Promise<"verified" | keyof typeof errors>;
  resendSeconds?: number;
}) {
  const [email, setEmail] = React.useState("");
  const [code, setCode] = React.useState("");
  const [sent, setSent] = React.useState(false);
  const [busy, setBusy] = React.useState(false);
  const [error, fail] = React.useState<keyof typeof errors>();
  const [remaining, count] = React.useState(0);
  const field = React.useRef<HTMLInputElement>(null);
  const id = React.useId();
  React.useEffect(() => {
    if (remaining > 0) {
      const timer = setTimeout(() => count(remaining - 1), 1000);
      return () => clearTimeout(timer);
    }
  }, [remaining]);
  React.useEffect(() => {
    if (!busy && (sent || error)) field.current?.focus();
  }, [busy, sent, error]);
  async function submit(check: boolean) {
    if (busy) return;
    setBusy(true);
    fail(undefined);
    try {
      if (check) {
        if (code.length !== 6) {
          fail("invalid");
          return;
        }
        const result = await verify(email.trim(), code);
        if (result !== "verified") fail(result);
      } else {
        await send(email.trim());
        setSent(true);
        setCode("");
        count(resendSeconds);
      }
    } catch {
      fail("retry");
    } finally {
      setBusy(false);
    }
  }
  return (
    <form
      style={{ ...surface, ...line }}
      onSubmit={(e) => {
        e.preventDefault();
        void submit(sent);
      }}
    >
      <label style={{ width: "100%" }}>
        {sent ? "Enter the 6-digit code sent to your email" : "Email"}
        <input
          ref={field}
          required
          disabled={busy}
          style={{
            ...control,
            cursor: "text",
            display: "block",
            width: "100%",
            boxSizing: "border-box",
          }}
          type={sent ? "text" : "email"}
          inputMode={sent ? "numeric" : "email"}
          autoComplete={sent ? "one-time-code" : "email"}
          value={sent ? code : email}
          aria-invalid={!!error}
          aria-describedby={error ? id : undefined}
          onChange={(e) => {
            fail(undefined);
            if (sent) setCode(e.target.value.replace(/\D/g, "").slice(0, 6));
            else setEmail(e.target.value);
          }}
        />
      </label>
      {error && (
        <span id={id} role="alert">
          {errors[error]}
        </span>
      )}
      <button style={control} disabled={busy}>
        {sent ? "Verify" : "Send code"}
      </button>
      {sent && (
        <>
          <button
            type="button"
            style={control}
            disabled={busy || remaining > 0}
            onClick={() => void submit(false)}
          >
            {remaining > 0 ? "Resend in " + remaining + "s" : "Resend code"}
          </button>
          <button
            type="button"
            style={control}
            disabled={busy}
            onClick={() => {
              setSent(false);
              setCode("");
              fail(undefined);
              field.current?.focus();
            }}
          >
            Change email
          </button>
        </>
      )}
    </form>
  );
}
