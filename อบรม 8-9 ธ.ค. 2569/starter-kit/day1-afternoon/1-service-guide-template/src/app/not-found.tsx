import Link from "next/link";

export default function NotFound() {
  return (
    <div className="max-w-xl mx-auto text-center py-20">
      <h1 className="text-3xl font-bold">ไม่พบหน้าที่ต้องการ</h1>
      <p className="text-muted mt-2">ลองค้นหาด้วยช่องค้นหาด้านบน หรือกลับไปเลือกบริการจากหน้าหลัก</p>
      <Link href="/" className="inline-block mt-6 px-4 py-2 rounded-lg bg-accent text-white">
        กลับหน้าหลัก
      </Link>
    </div>
  );
}
