"use client";

import { useState, useRef, useEffect } from "react";
import { Download, FileText } from "lucide-react";
import { useLocale } from "@/components/locale-provider";
import { cn } from "@/lib/utils";

const CV_LANGUAGES = [
  { code: "TR", label: "turkish" },
  { code: "EN", label: "english" },
] as const;

const CV_FORMATS = [
  { ext: "pdf", name: "PDF" },
  { ext: "docx", name: "Word" },
] as const;

/**
 * CV butonu: dil ve dosya bicimi (PDF / Word) secimi sunar.
 * variant="icon" basliktaki ikon-only hali; uzerine gelince ipucu cikar.
 */
export function CvDownload({ variant = "button" }: { variant?: "button" | "icon" }) {
  const { t } = useLocale();
  const [open, setOpen] = useState(false);
  const wrapperRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!open) return;

    const onPointerDown = (e: MouseEvent | TouchEvent) => {
      if (!wrapperRef.current?.contains(e.target as Node)) setOpen(false);
    };
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") setOpen(false);
    };

    document.addEventListener("mousedown", onPointerDown);
    document.addEventListener("keydown", onKey);
    return () => {
      document.removeEventListener("mousedown", onPointerDown);
      document.removeEventListener("keydown", onKey);
    };
  }, [open]);

  const pillClass =
    "rounded-md border border-border-token px-2 py-1 text-xs font-medium text-muted-fg transition-colors hover:border-accent-token/50 hover:bg-accent-soft hover:text-accent-token";

  const isIcon = variant === "icon";

  return (
    <div className="group/cv relative" ref={wrapperRef}>
      <button
        type="button"
        onClick={() => setOpen((prev) => !prev)}
        aria-expanded={open}
        aria-haspopup="menu"
        aria-label={isIcon ? t.common.downloadCv : undefined}
        className={cn(
          "inline-flex cursor-pointer items-center justify-center border border-border-token bg-card font-medium text-foreground transition-colors hover:border-accent-token/50",
          isIcon
            ? "size-9 rounded-full text-muted-fg hover:text-foreground"
            : "gap-2 rounded-xl px-5 py-2.5 text-sm",
        )}
      >
        {isIcon ? (
          <FileText size={16} />
        ) : (
          <>
            <Download size={15} />
            {t.common.downloadCv}
          </>
        )}
      </button>

      {/* Ikon halinde uzerine gelince cikan ipucu */}
      {isIcon && !open && (
        <span
          role="tooltip"
          className="pointer-events-none absolute top-full left-1/2 z-30 mt-2 -translate-x-1/2 rounded-lg border border-border-token bg-card px-2.5 py-1.5 text-xs whitespace-nowrap text-foreground opacity-0 shadow-lg transition-opacity group-hover/cv:opacity-100"
        >
          {t.common.downloadCv}
        </span>
      )}

      {open && (
        <div
          role="menu"
          className={cn(
            "absolute top-full z-30 mt-2 w-56 overflow-hidden rounded-lg border border-border-token bg-card shadow-lg",
            isIcon ? "right-0" : "left-0",
          )}
        >
          <p className="border-b border-border-token px-3 py-2 text-xs text-muted-fg">
            {t.common.chooseCv}
          </p>
          {CV_LANGUAGES.map(({ code, label }) => (
            <div
              key={code}
              className="flex items-center justify-between gap-3 px-3 py-2"
            >
              <span className="text-sm text-foreground">{t.common[label]}</span>
              <div className="flex gap-1.5">
                {CV_FORMATS.map(({ ext, name }) => {
                  const file = `Tuna_Parlak_CV_${code}.${ext}`;
                  return (
                    <a
                      key={ext}
                      role="menuitem"
                      href={`/${file}`}
                      download={file}
                      onClick={() => setOpen(false)}
                      aria-label={`${t.common[label]} ${name}`}
                      className={pillClass}
                    >
                      {name}
                    </a>
                  );
                })}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
