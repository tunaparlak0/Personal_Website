import type { NextConfig } from "next";

const isDev = process.env.NODE_ENV !== "production";

// reCAPTCHA v2, betigini google.com/gstatic.com'dan yukler ve kendi iframe'ini acar.
const RECAPTCHA = "https://www.google.com/recaptcha/ https://www.gstatic.com/recaptcha/";

const contentSecurityPolicy = [
  "default-src 'self'",
  // Next.js satir ici betik uretir; gelistirme modunda hot reload icin eval gerekir.
  `script-src 'self' 'unsafe-inline' ${isDev ? "'unsafe-eval' " : ""}${RECAPTCHA}`,
  // framer-motion ve Next.js satir ici stil kullanir.
  "style-src 'self' 'unsafe-inline'",
  "img-src 'self' data: blob: https://www.gstatic.com/recaptcha/",
  "font-src 'self' data:",
  `connect-src 'self' https://www.google.com/recaptcha/${isDev ? " ws: wss:" : ""}`,
  "frame-src https://www.google.com/recaptcha/ https://recaptcha.google.com/recaptcha/",
  "frame-ancestors 'none'",
  "object-src 'none'",
  "base-uri 'self'",
  "form-action 'self'",
  ...(isDev ? [] : ["upgrade-insecure-requests"]),
].join("; ");

const securityHeaders = [
  { key: "Content-Security-Policy", value: contentSecurityPolicy },
  { key: "X-Frame-Options", value: "DENY" },
  { key: "X-Content-Type-Options", value: "nosniff" },
  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
  {
    key: "Permissions-Policy",
    value: "camera=(), microphone=(), geolocation=(), payment=(), usb=()",
  },
  { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains" },
];

const nextConfig: NextConfig = {
  poweredByHeader: false,
  async headers() {
    return [{ source: "/:path*", headers: securityHeaders }];
  },
};

export default nextConfig;
