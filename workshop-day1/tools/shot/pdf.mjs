// Render manual.html to PDF with the installed Chrome and report pages that overflow.
// usage: node pdf.mjs <manual.html> <out.pdf>
import puppeteer from "puppeteer-core";
import { pathToFileURL } from "node:url";
const [src, out] = process.argv.slice(2);
const browser = await puppeteer.launch({ executablePath: "C:/Program Files/Google/Chrome/Application/chrome.exe", headless: "new" });
const page = await browser.newPage();
await page.goto(pathToFileURL(src).href, { waitUntil: "networkidle0", timeout: 120000 });
await page.evaluate(() => document.fonts.ready);
await new Promise((r) => setTimeout(r, 800));
const rep = await page.evaluate(() => [...document.querySelectorAll(".page")].map((p, i) => {
  const b = p.querySelector(".body");
  const last = b && b.lastElementChild;
  const pad = b ? parseFloat(getComputedStyle(b).paddingBottom) : 0;
  const free = last ? Math.round(b.getBoundingClientRect().bottom - pad - last.getBoundingClientRect().bottom) : 0;
  const broken = [...p.querySelectorAll("img")].filter((im) => !im.naturalWidth).map((im) => im.getAttribute("src"));
  return { n: i + 1, over: b ? Math.max(0, b.scrollHeight - b.clientHeight) : 0, free, broken };
}));
for (const r of rep) console.log(`p${String(r.n).padStart(2, "0")} over=${r.over} free=${r.free}${r.broken.length ? " BROKEN " + r.broken.join(",") : ""}`);
await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
await browser.close();
console.log("pages", rep.length);
