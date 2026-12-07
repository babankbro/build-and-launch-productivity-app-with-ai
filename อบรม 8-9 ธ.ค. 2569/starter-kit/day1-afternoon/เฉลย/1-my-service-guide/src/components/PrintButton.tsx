"use client";

import { Printer } from "lucide-react";

export default function PrintButton() {
  return (
    <button
      type="button"
      onClick={() => window.print()}
      className="no-print print:hidden inline-flex items-center gap-1.5 text-sm font-medium border border-line rounded-xl bg-card px-3.5 py-1.5 hover:border-accent/60 hover:text-accent transition cursor-pointer"
    >
      <Printer size={15} className="text-accent" />
      พิมพ์หน้านี้
    </button>
  );
}
