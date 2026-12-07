import type { Metadata } from "next";
import { Sarabun } from "next/font/google";
import "./globals.css";
import { SITE, getAllServiceMeta, buildSearchIndex } from "@/lib/content";
import Header from "@/components/Header";
import Sidebar from "@/components/Sidebar";

const sarabun = Sarabun({
  variable: "--font-sarabun",
  subsets: ["thai", "latin"],
  weight: ["300", "400", "500", "600", "700"],
});

export const metadata: Metadata = {
  title: { default: `${SITE.name} — ${SITE.tagline}`, template: `%s | ${SITE.name}` },
  description: SITE.description,
};

// ตั้งธีมก่อน hydrate เพื่อไม่ให้กะพริบ
const themeScript = `(function(){try{var t=localStorage.getItem('theme');if(t==='dark'){document.documentElement.classList.add('dark')}}catch(e){}})();`;

export default function RootLayout({ children }: { children: React.ReactNode }) {
  const services = getAllServiceMeta();
  const index = buildSearchIndex();
  return (
    <html lang="th" className={`${sarabun.variable} h-full antialiased`} suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: themeScript }} />
      </head>
      <body className="min-h-full flex flex-col">
        <Header index={index} services={services} />
        <div className="flex flex-1 max-w-[1400px] w-full mx-auto">
          <Sidebar services={services} />
          <main className="flex-1 min-w-0 px-4 sm:px-8 py-8">{children}</main>
        </div>
        <footer className="border-t border-line text-center text-sm text-muted py-6 px-4">
          {SITE.name} · {SITE.org} · ปรับปรุงล่าสุด {SITE.updated}
        </footer>
      </body>
    </html>
  );
}
