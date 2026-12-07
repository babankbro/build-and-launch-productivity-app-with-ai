import Link from "next/link";
import { ArrowRight, Clock, FileText, FolderOpen, HelpCircle, Phone } from "lucide-react";
import { SITE, getAllServices, getFaq, getHeadings } from "@/lib/content";

export default function Home() {
  const services = getAllServices();
  const frequentServices = services.slice(0, 3);
  const categories = [...new Set(services.map((s) => s.meta.category))];
  const faqCount = getHeadings(getFaq(), 2).length + services.reduce((n, s) => n + getHeadings(s.body, 3).length, 0);

  return (
    <div className="max-w-5xl mx-auto">
      {/* Hero */}
      <section className="mb-8">
        <span className="inline-flex items-center gap-1.5 text-xs text-accent bg-accent-soft/50 rounded-full px-3 py-1">
          <FileText size={13} /> คู่มือบริการ · ปรับปรุงล่าสุด {SITE.updated}
        </span>
        <h1 className="text-3xl sm:text-4xl font-bold mt-4 leading-tight">{SITE.name}</h1>
        <p className="text-lg text-muted mt-1">{SITE.org}</p>
        <p className="mt-4 leading-relaxed">{SITE.description}</p>
        <div className="mt-5 flex flex-wrap items-center gap-2" aria-label="บริการที่ใช้บ่อย">
          <span className="text-xs font-semibold text-muted mr-1">บริการที่ใช้บ่อย:</span>
          {frequentServices.map(({ meta }) => (
            <Link
              key={meta.slug}
              href={`/service/${meta.slug}/`}
              className="inline-flex items-center gap-1.5 text-sm font-medium border border-line rounded-xl bg-card px-3.5 py-2 hover:border-accent/60 hover:text-accent transition"
            >
              {meta.title}
              <ArrowRight size={14} className="text-muted" />
            </Link>
          ))}
        </div>
      </section>

      {/* Stats */}
      <section className="grid grid-cols-2 md:grid-cols-4 gap-3 mb-10">
        <Stat icon={<FileText size={18} />} big={`${services.length} บริการ`} small="มีขั้นตอนและเอกสารครบ" />
        <Stat icon={<FolderOpen size={18} />} big={`${categories.length} หมวด`} small={categories.slice(0, 2).join(" · ")} />
        <Stat icon={<HelpCircle size={18} />} big={`${faqCount} คำถาม`} small="คำถามพบบ่อยพร้อมคำตอบ" />
        <Stat icon={<Phone size={18} />} big="ติดต่อ" small={SITE.phone} />
      </section>

      {/* Services by category */}
      {categories.map((cat) => (
        <section key={cat} className="mb-8">
          <h2 className="font-bold text-xl mb-3 flex items-center gap-2">
            <FolderOpen size={19} className="text-accent" /> {cat}
          </h2>
          <div className="grid md:grid-cols-2 gap-3">
            {services
              .filter((s) => s.meta.category === cat)
              .map(({ meta }) => (
                <Link
                  key={meta.slug}
                  href={`/service/${meta.slug}/`}
                  className="group border border-line rounded-2xl bg-card p-5 hover:border-accent/50 transition block"
                >
                  <div className="font-bold text-lg group-hover:text-accent flex items-center justify-between gap-2">
                    {meta.title}
                    <ArrowRight size={17} className="shrink-0 text-muted group-hover:text-accent" />
                  </div>
                  <p className="text-sm mt-1.5">{meta.summary}</p>
                  <div className="flex flex-wrap gap-2 mt-3 text-xs text-muted">
                    <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md border border-line">
                      <Clock size={12} /> {meta.time}
                    </span>
                    <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md border border-line">
                      <Phone size={12} /> {meta.contact}
                    </span>
                  </div>
                </Link>
              ))}
          </div>
        </section>
      ))}
    </div>
  );
}

function Stat({ icon, big, small }: { icon: React.ReactNode; big: string; small: string }) {
  return (
    <div className="border border-line rounded-2xl bg-card p-4">
      <div className="text-accent mb-1.5">{icon}</div>
      <div className="font-bold">{big}</div>
      <div className="text-xs text-muted truncate">{small}</div>
    </div>
  );
}
