import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // เนื้อหาทั้งหมดอ่านจากไฟล์ markdown ตอน build จึงส่งออกเป็นเว็บ static ทั้งเว็บ (โฟลเดอร์ out)
  // ฝากที่ Vercel ได้ และเสิร์ฟด้วย nginx ใน Docker ได้
  output: "export",
  trailingSlash: true,
  images: { unoptimized: true },
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
