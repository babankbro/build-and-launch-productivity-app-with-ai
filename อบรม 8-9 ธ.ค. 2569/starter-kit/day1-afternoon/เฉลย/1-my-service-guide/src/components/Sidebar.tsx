import type { ServiceMeta } from "@/lib/content";
import SidebarNav from "./SidebarNav";

export default function Sidebar({ services }: { services: ServiceMeta[] }) {
  return (
    <aside className="hidden lg:block w-72 shrink-0 border-r border-line">
      <div className="sticky top-16 max-h-[calc(100vh-4rem)] overflow-y-auto px-4 py-6">
        <SidebarNav services={services} />
      </div>
    </aside>
  );
}
