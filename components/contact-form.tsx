"use client";

import { useState, useRef } from "react";
import ReCAPTCHA from "react-google-recaptcha";
import { useTheme } from "next-themes";
import { CheckCircle2, Loader2, Send } from "lucide-react";
import { useLocale } from "@/components/locale-provider";

type Status = "idle" | "loading" | "success" | "error";
type ErrorKind = "generic" | "captcha" | "server" | "rate";

export function ContactForm() {
  const [formStatus, setFormStatus] = useState<Status>("idle");
  const [errorKind, setErrorKind] = useState<ErrorKind>("generic");
  const [captchaToken, setCaptchaToken] = useState<string | null>(null);
  const recaptchaRef = useRef<ReCAPTCHA>(null);
  const siteKey = process.env.NEXT_PUBLIC_RECAPTCHA_SITE_KEY ?? "";
  const { resolvedTheme } = useTheme();
  const { locale, t } = useLocale();

  function resetCaptcha() {
    setCaptchaToken(null);
    recaptchaRef.current?.reset();
  }

  async function handleSubmit(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (!captchaToken) return;

    const form = e.currentTarget;
    setFormStatus("loading");

    const formData = new FormData(form);
    const data = {
      name: formData.get("name"),
      email: formData.get("email"),
      message: formData.get("message"),
      captchaToken,
    };

    try {
      const response = await fetch("/api/contact", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });

      if (response.ok) {
        // Onay ekrani kalici gosterilir; kullanici isterse yeni mesaj baslatir.
        setFormStatus("success");
        form.reset();
      } else {
        // Hatada formdaki metin korunur, captcha yeniden isaretlenince tekrar denenebilir.
        const data = await response.json().catch(() => ({}));
        // 429: hiz siniri, 400 + code=captcha: dogrulama reddedildi,
        // diger 400: gecersiz alan, 5xx: sunucu/e-posta servisi sorunu
        setErrorKind(
          response.status === 429
            ? "rate"
            : response.status === 400
              ? data.code === "captcha"
                ? "captcha"
                : "generic"
              : "server",
        );
        setFormStatus("error");
        console.error("İletişim formu hatası:", response.status, data);
      }
    } catch (err) {
      setErrorKind("generic");
      setFormStatus("error");
      console.error("İletişim formu ağ hatası:", err);
    } finally {
      resetCaptcha();
    }
  }

  const fieldClass =
    "w-full rounded-lg border border-border-token bg-card px-3.5 py-2.5 text-sm text-foreground placeholder:text-muted-fg/70 outline-none transition-colors focus:border-accent-token disabled:opacity-50";

  const disabled = formStatus === "loading";

  if (formStatus === "success") {
    return (
      <div
        role="status"
        className="flex flex-col items-start gap-3 rounded-2xl border border-border-token bg-card p-6"
      >
        <CheckCircle2 size={28} className="text-emerald-500" />
        <div>
          <p className="font-semibold text-foreground">{t.contact.sentTitle}</p>
          <p className="mt-1 text-sm text-muted-fg">{t.contact.sentText}</p>
        </div>
        <button
          type="button"
          onClick={() => setFormStatus("idle")}
          className="mt-1 cursor-pointer rounded-lg border border-border-token px-4 py-2 text-sm font-medium text-foreground transition-colors hover:border-accent-token/50"
        >
          {t.contact.sendAnother}
        </button>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <div className="grid gap-4 sm:grid-cols-2">
        <div>
          <label
            htmlFor="name"
            className="mb-1.5 block text-xs font-medium text-muted-fg"
          >
            {t.contact.name}
          </label>
          <input
            type="text"
            name="name"
            maxLength={100}
            id="name"
            required
            disabled={disabled}
            className={fieldClass}
            placeholder={t.contact.namePlaceholder}
          />
        </div>

        <div>
          <label
            htmlFor="email"
            className="mb-1.5 block text-xs font-medium text-muted-fg"
          >
            {t.contact.email}
          </label>
          <input
            type="email"
            name="email"
            maxLength={254}
            id="email"
            required
            disabled={disabled}
            className={fieldClass}
            placeholder={t.contact.emailPlaceholder}
          />
        </div>
      </div>

      <div>
        <label
          htmlFor="message"
          className="mb-1.5 block text-xs font-medium text-muted-fg"
        >
          {t.contact.message}
        </label>
        <textarea
          name="message"
          maxLength={5000}
          id="message"
          rows={4}
          required
          disabled={disabled}
          className={`${fieldClass} resize-none`}
          placeholder={t.contact.messagePlaceholder}
        />
      </div>

      <div className="flex justify-center sm:justify-start">
        {siteKey ? (
          <ReCAPTCHA
            // Tema ya da dil degisince widget'in yeniden olusmasi icin key veriyoruz
            key={`${resolvedTheme === "dark" ? "dark" : "light"}-${locale}`}
            hl={locale}
            ref={recaptchaRef}
            sitekey={siteKey}
            onChange={(token) => setCaptchaToken(token)}
            theme={resolvedTheme === "dark" ? "dark" : "light"}
          />
        ) : (
          <p className="rounded-lg border border-red-500/40 bg-red-500/10 px-3 py-2 text-sm text-red-500">
            {t.contact.captchaMissing}
          </p>
        )}
      </div>

      <button
        type="submit"
        disabled={disabled || !captchaToken}
        className="inline-flex w-full items-center justify-center gap-2 rounded-lg bg-accent-token px-4 py-2.5 text-sm font-medium text-white transition-opacity hover:opacity-90 disabled:cursor-not-allowed disabled:opacity-40 sm:w-auto cursor-pointer"
      >
        {formStatus === "loading" ? (
          <>
            <Loader2 size={16} className="animate-spin" /> {t.contact.sending}
          </>
        ) : (
          <>
            <Send size={16} /> {t.contact.send}
          </>
        )}
      </button>

      {formStatus === "error" && (
        <p className="text-sm text-red-500">
          {errorKind === "captcha"
            ? t.contact.errorCaptcha
            : errorKind === "server"
              ? t.contact.errorServer
              : errorKind === "rate"
                ? t.contact.errorRate
                : t.contact.errorText}
        </p>
      )}
    </form>
  );
}
