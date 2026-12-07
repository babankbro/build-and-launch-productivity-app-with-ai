import type { Metadata } from "next";
import Link from "next/link";
import { HelpCircle } from "lucide-react";
import { getAllServices, getFaq, getHeadings } from "@/lib/content";
import Markdown from "@/components/Markdown";
import Breadcrumb from "@/components/Breadcrumb";

export const metadata: Metadata = { title: "คำถามพบบ่อย" };

export default function FaqPage() {
  const services = getAllServices();
  return (
    <article className="max-w-4xl mx-auto">
      <Breadcrumb items={[{ label: "คำถามพบบ่อย" }]} />
      <header className="mb-6">
        <span className="inline-flex items-center gap-1.5 text-xs text-accent bg-accent-soft/50 rounded-full px-3 py-1">
          <HelpCircle size={13} /> FAQ
        </span>
        <h1 className="text-3xl font-bold mt-3">คำถามพบบ่อย</h1>
        <p className="text-muted mt-1">คำถามทั่วไปของหน่วยงาน และคำถามของแต่ละบริการ</p>
      </header>

      <Markdown>{getFaq()}</Markdown>

      <section className="mt-10">
        <h2 className="font-bold text-xl mb-3">คำถามแยกตามบริการ</h2>
        <div className="space-y-3">
          {services.map(({ meta, body }) => {
            const qs = getHeadings(body, 3);
            if (qs.length === 0) return null;
            return (
              <div key={meta.slug} className="border border-line rounded-2xl bg-card p-5">
                <Link href={`/service/${meta.slug}/`} className="font-bold hover:text-accent">
                  {meta.title}
                </Link>
                <ul className="list-disc pl-5 mt-2 text-sm space-y-1">
                  {qs.map((q) => (
                    <li key={q}>{q}</li>
                  ))}
                </ul>
              </div>
            );
          })}
        </div>
      </section>
    </article>
  );
}
