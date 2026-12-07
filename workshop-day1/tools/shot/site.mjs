// Screenshot a public URL. usage: node site.mjs <url> <out.jpg> [width] [height]
import puppeteer from "puppeteer-core";
const [url, out, w = "1366", h = "860"] = process.argv.slice(2);
const browser = await puppeteer.launch({ executablePath: "C:/Program Files/Google/Chrome/Application/chrome.exe", headless: "new", args: ["--hide-scrollbars"] });
const page = await browser.newPage();
await page.setViewport({ width: +w, height: +h, deviceScaleFactor: 1.5 });
await page.emulateMediaFeatures([{ name: "prefers-color-scheme", value: "light" }]);
await page.goto(url, { waitUntil: "networkidle2", timeout: 60000 });
await new Promise((r) => setTimeout(r, 1200));
await page.screenshot({ path: out, type: "jpeg", quality: 84 });
console.log("OK", await page.title());
await browser.close();
