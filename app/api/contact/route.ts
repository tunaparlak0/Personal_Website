import { NextResponse } from "next/server";
import { Resend } from "resend";
import { profile } from "@/lib/content";

const resend = new Resend(process.env.RESEND_API_KEY);

/** Kullanici metnini e-posta HTML'ine gomerken etiket olarak yorumlanmasini engeller. */
function escapeHtml(value: unknown) {
  return String(value ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

const LIMITS = { name: 100, email: 254, message: 5000, captchaToken: 4000 };
const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

// reCAPTCHA token'i yalnizca bu alan adlarinda cozulmus olmali.
const ALLOWED_HOSTNAMES = new Set([
  "tunaparlak.site",
  "www.tunaparlak.site",
  "portfolyowebsite-wine.vercel.app",
  "localhost",
]);

// Basit IP bazli hiz siniri. Sunucusuz ortamda her ornek kendi sayacini tutar,
// yani kesin bir sinir degil; captcha ile birlikte toplu gonderimi yavaslatir.
const RATE_LIMIT = { max: 5, windowMs: 10 * 60 * 1000 };
const requestLog = new Map<string, number[]>();

function isRateLimited(ip: string) {
  const now = Date.now();
  const recent = (requestLog.get(ip) ?? []).filter(
    (t) => now - t < RATE_LIMIT.windowMs,
  );
  recent.push(now);
  requestLog.set(ip, recent);
  if (requestLog.size > 1000) {
    for (const [key, times] of requestLog) {
      if (times.every((t) => now - t >= RATE_LIMIT.windowMs)) requestLog.delete(key);
    }
  }
  return recent.length > RATE_LIMIT.max;
}

function clientIp(request: Request) {
  return (
    request.headers.get("x-forwarded-for")?.split(",")[0]?.trim() ||
    request.headers.get("x-real-ip") ||
    "unknown"
  );
}

/** Alan bir metin degilse ya da sinirlari asiyorsa null doner. */
function readField(value: unknown, max: number) {
  if (typeof value !== "string") return null;
  const trimmed = value.trim();
  return trimmed && trimmed.length <= max ? trimmed : null;
}

export async function POST(request: Request) {
  try {
    if (isRateLimited(clientIp(request))) {
      return NextResponse.json(
        { error: "Çok fazla istek, lütfen biraz sonra tekrar deneyin" },
        { status: 429 },
      );
    }

    let body: Record<string, unknown>;
    try {
      body = await request.json();
    } catch {
      return NextResponse.json({ error: "Geçersiz istek" }, { status: 400 });
    }
    if (!body || typeof body !== "object") {
      return NextResponse.json({ error: "Geçersiz istek" }, { status: 400 });
    }

    const name = readField(body.name, LIMITS.name);
    const email = readField(body.email, LIMITS.email);
    const message = readField(body.message, LIMITS.message);
    const captchaToken = readField(body.captchaToken, LIMITS.captchaToken);

    if (!name || !email || !message) {
      return NextResponse.json({ error: "Eksik ya da geçersiz alan" }, { status: 400 });
    }
    if (!EMAIL_PATTERN.test(email)) {
      return NextResponse.json({ error: "Geçersiz e-posta" }, { status: 400 });
    }

    // 1. ADIM: CAPTCHA DOGRULAMASI
    if (!captchaToken) {
      return NextResponse.json({ error: "Captcha bulunamadı", code: "captcha" }, { status: 400 });
    }

    const secret = process.env.RECAPTCHA_SECRET_KEY;
    if (!secret) {
      console.error("RECAPTCHA_SECRET_KEY tanımlı değil.");
      return NextResponse.json(
        { error: "Sunucu tarafında reCAPTCHA yapılandırılmamış" },
        { status: 500 },
      );
    }

    const captchaResponse = await fetch(
      "https://www.google.com/recaptcha/api/siteverify",
      {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: new URLSearchParams({ secret, response: captchaToken }),
      },
    );
    const captchaData = await captchaResponse.json();

    if (!captchaData.success || !ALLOWED_HOSTNAMES.has(captchaData.hostname)) {
      // Orn: invalid-input-secret (secret yanlis), invalid-input-response (token bozuk)
      console.error(
        "reCAPTCHA doğrulaması başarısız:",
        captchaData["error-codes"],
        captchaData.hostname,
      );
      return NextResponse.json(
        { error: "Captcha doğrulaması başarısız oldu", code: "captcha" },
        { status: 400 },
      );
    }

    // 2. ADIM: MAIL GONDERME
    if (!process.env.RESEND_API_KEY) {
      console.error("RESEND_API_KEY tanımlı değil.");
      return NextResponse.json(
        { error: "Sunucu tarafında e-posta yapılandırılmamış" },
        { status: 500 },
      );
    }

    const { data, error } = await resend.emails.send({
      from: "Portfolyo İletişim <onboarding@resend.dev>",
      to: profile.email,
      // Gelen kutusundan dogrudan gonderene cevap verilebilsin
      replyTo: email,
      // Satir sonlari konu basligina ek baslik enjekte edilmesin diye silinir.
      subject: `Portfolyo — ${name.replace(/[\r\n]+/g, " ")}`,
      html: `
        <h3>Portfolyondan yeni bir mesaj var</h3>
        <p><strong>Gönderen:</strong> ${escapeHtml(name)} (${escapeHtml(email)})</p>
        <p><strong>Mesaj:</strong></p>
        <p>${escapeHtml(message).replace(/\n/g, "<br />")}</p>
        <hr />
        <p style="font-size:12px;color:gray;">Bu mesaj reCAPTCHA ile doğrulanmıştır.</p>
      `,
    });

    // Resend hata firlatmaz, {data, error} doner. Bu kontrol olmadan
    // gonderilemeyen mesajlar da "basarili" gorunur.
    if (error) {
      console.error("Resend gönderimi başarısız:", error);
      return NextResponse.json(
        { error: "E-posta gönderilemedi" },
        { status: 502 },
      );
    }

    return NextResponse.json({ id: data?.id });
  } catch (error) {
    console.error("İletişim formu hatası:", error);
    return NextResponse.json({ error: "Beklenmeyen hata" }, { status: 500 });
  }
}
