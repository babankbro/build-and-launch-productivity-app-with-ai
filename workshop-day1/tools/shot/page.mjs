// Screenshot a page after scrolling to a text. usage: node page.mjs <url> <out.jpg> <text to scroll to> [dark]
import puppeteer from "puppeteer-core";
const [url, out, text, dark] = process.argv.slice(2);
const browser = await puppeteer.launch({ executablePath: "C:/Program Files/Google/Chrome/Application/chrome.exe", headless: "new", args: ["--hide-scrollbars"] });
const page = await browser.newPage();
await page.setViewport({ width: 1366, height: 860, deviceScaleFactor: 1.3 });
await page.goto(url, { waitUntil: "networkidle2", timeout: 60000 });
if (dark) await page.evaluate(() => document.documentElement.classList.add("dark"));
const info = await page.evaluate((t) => {
  const el = [...document.querySelectorAll("article h2, article p, article li")].find((e) => e.textContent.includes(t));
  if (el) el.scrollIntoView({ block: "start" });
  window.scrollBy(0, -90);
  const logos = [...document.querySelectorAll("article img.tool-logo")];
  return { found: !!el, logos: logos.length, broken: logos.filter((i) => i.complete && !i.naturalWidth).length, figures: document.querySelectorAll("article span.block img[src*='/logos/']").length };
}, text);
await new Promise((r) => setTimeout(r, 900));
await page.screenshot({ path: out, type: "jpeg", quality: 82 });
console.log(JSON.stringify(info));
await browser.close();
