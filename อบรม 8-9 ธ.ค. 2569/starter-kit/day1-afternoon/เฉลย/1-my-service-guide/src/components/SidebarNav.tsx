"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { Home, HelpCircle, Phone, FolderOpen } from "lucide-react";
import type { ServiceMeta } from "@/lib/content";

const PAGES = [
  { href: "/", label: "หน้าหลัก", icon: Home },
  { href: "/faq/", label: "คำถามพบบ่อย", icon: HelpCircle },
  { href: "/contact/", label: "ติดต่อหน่วยงาน", icon: Phone },
];

export default function SidebarNav({ services, onNavigate }: { services: ServiceMeta[]; onNavigate?: () => void }) {
  const path = usePathname();
  const isActive = (href: string) => (href === "/" ? path === "/" : path.startsWith(href.replace(/\/$/, "")));
  const categories = [...new Set(services.map((s) => s.category))];

  return (
    <nav className="text-sm" aria-label="เมนูหลัก">
      <ul className="space-y-0.5 mb-6">
        {PAGES.map(({ href, label, icon: Icon }) => (
          <li key={href}>
            <Link
              href={href}
              onClick={onNavigate}
              className={`flex items-center gap-2 px-2.5 py-1.5 rounded-lg hover:bg-accent-soft/40 ${isActive(href) ? "bg-accent-soft/60 text-accent font-semibold" : ""}`}
            >
              <Icon size={15} /> {label}
            </Link>
          </li>
        ))}
      </ul>
      {categories.map((cat) => (
        <div key={cat} className="mb-5">
          <div className="text-xs font-semibold text-muted tracking-wide mb-2 flex items-center gap-1.5">
            <FolderOpen size={13} /> {cat}
          </div>
          <ul className="space-y-0.5">
            {services
              .filter((s) => s.category === cat)
              .map((s) => (
                <li key={s.slug}>
                  <Link
                    href={`/service/${s.slug}/`}
                    onClick={onNavigate}
                    className={`block px-2.5 py-1.5 rounded-lg hover:bg-accent-soft/40 leading-snug ${isActive(`/service/${s.slug}`) ? "bg-accent-soft/60 text-accent font-semibold" : ""}`}
                  >
                    {s.title}
                  </Link>
                </li>
              ))}
          </ul>
        </div>
      ))}
    </nav>
  );
}
