import { notFound } from "next/navigation";
import type { Metadata } from "next";
import Link from "next/link";
import { ArrowLeft, ArrowRight, Clock, FolderOpen, Phone } from "lucide-react";
import { getAllServices, getService, getServiceSlugs } from "@/lib/content";
import Markdown from "@/components/Markdown";
import Breadcrumb from "@/components/Breadcrumb";
import PrintButton from "@/components/PrintButton";

export const dynamicParams = false;

export function generateStaticParams() {
  return getServiceSlugs().map((slug) => ({ slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const { slug } = await params;
  const s = getService(slug);
  return { title: s ? s.meta.title : "ไม่พบบริการ" };
}

export default async function ServicePage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const service = getService(slug);
  if (!service) notFound();
  const { meta, body } = service;
  const all = getAllServices();
  const i = all.findIndex((s) => s.meta.slug === slug);
  const prev = i > 0 ? all[i - 1].meta : undefined;
  const next = i < all.length - 1 ? all[i + 1].meta : undefined;

  return (
    <article className="max-w-4xl mx-auto">
      <Breadcrumb items={[{ label: meta.category }, { label: meta.title }]} />

      <header className="mb-6">
        <span className="inline-flex items-center gap-1.5 text-xs text-accent bg-accent-soft/50 rounded-full px-3 py-1">
          <FolderOpen size={13} /> {meta.category}
        </span>
        <h1 className="text-3xl font-bold mt-3">{meta.title}</h1>
        <div className="mt-3 no-print print:hidden">
          <PrintButton />
        </div>
        <p className="mt-3">{meta.summary}</p>
        <div className="grid sm:grid-cols-2 gap-3 mt-4 text-sm">
          <div className="border border-line rounded-xl bg-card px-4 py-3 flex items-center gap-2.5">
            <Clock size={17} className="text-accent shrink-0" />
            <span>
              <span className="block text-xs text-muted">ระยะเวลาดำเนินการ</span>
              <span className="font-semibold">{meta.time}</span>
            </span>
          </div>
          <div className="border border-line rounded-xl bg-card px-4 py-3 flex items-center gap-2.5">
            <Phone size={17} className="text-accent shrink-0" />
            <span>
              <span className="block text-xs text-muted">ผู้รับผิดชอบ</span>
              <span className="font-semibold">{meta.contact}</span>
            </span>
          </div>
        </div>
      </header>

      <Markdown>{body}</Markdown>

      <nav className="grid sm:grid-cols-2 gap-3 mt-10 no-print" aria-label="บริการก่อนหน้าและถัดไป">
        {prev ? (
          <Link href={`/service/${prev.slug}/`} className="border border-line rounded-xl bg-card px-4 py-3 hover:border-accent/50">
            <span className="text-xs text-muted flex items-center gap-1">
              <ArrowLeft size={12} /> ก่อนหน้า
            </span>
            <span className="font-semibold">{prev.title}</span>
          </Link>
        ) : (
          <span />
        )}
        {next && (
          <Link href={`/service/${next.slug}/`} className="border border-line rounded-xl bg-card px-4 py-3 hover:border-accent/50 sm:text-right">
            <span className="text-xs text-muted flex items-center gap-1 sm:justify-end">
              ถัดไป <ArrowRight size={12} />
            </span>
            <span className="font-semibold">{next.title}</span>
          </Link>
        )}
      </nav>
    </article>
  );
}
