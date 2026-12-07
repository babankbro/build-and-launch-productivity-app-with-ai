import type { Metadata } from "next";
import { Clock, Mail, MapPin, Phone } from "lucide-react";
import { SITE } from "@/lib/content";
import Breadcrumb from "@/components/Breadcrumb";

export const metadata: Metadata = { title: "ติดต่อหน่วยงาน" };

export default function ContactPage() {
  const rows = [
    { icon: Phone, label: "โทรศัพท์", value: SITE.phone },
    { icon: Mail, label: "อีเมล", value: SITE.email },
    { icon: MapPin, label: "สถานที่", value: SITE.location },
    { icon: Clock, label: "เวลาทำการ", value: SITE.hours },
  ];
  return (
    <article className="max-w-4xl mx-auto">
      <Breadcrumb items={[{ label: "ติดต่อหน่วยงาน" }]} />
      <h1 className="text-3xl font-bold">ติดต่อหน่วยงาน</h1>
      <p className="text-muted mt-1">
        {SITE.name} · {SITE.org}
      </p>
      <div className="grid sm:grid-cols-2 gap-3 mt-6">
        {rows.map(({ icon: Icon, label, value }) => (
          <div key={label} className="border border-line rounded-2xl bg-card p-5 flex items-start gap-3">
            <span className="grid place-items-center w-10 h-10 rounded-lg bg-accent-soft/60 text-accent shrink-0">
              <Icon size={19} />
            </span>
            <span>
              <span className="block text-xs text-muted">{label}</span>
              <span className="font-semibold">{value}</span>
            </span>
          </div>
        ))}
      </div>
    </article>
  );
}
