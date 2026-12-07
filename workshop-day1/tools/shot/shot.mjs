// Take real screenshots of a static site folder with the installed Chrome.
// usage: node shot.mjs jobs.json
// job: { dir, path?, out, width?, height?, mobile?, fullPage?, actions?: [{click}|{type:[sel,text]}|{key}|{wait}|{eval}|{select:[sel,value]}] }
import fs from "node:fs";
import http from "node:http";
import path from "node:path";
import puppeteer from "puppeteer-core";

const CHROME = "C:/Program Files/Google/Chrome/Application/chrome.exe";
const jobs = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const servers = new Map();

const MIME = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8", ".csv": "text/csv; charset=utf-8", ".json": "application/json", ".png": "image/png", ".svg": "image/svg+xml", ".ico": "image/x-icon", ".woff2": "font/woff2", ".txt": "text/plain; charset=utf-8", ".md": "text/markdown; charset=utf-8" };
async function serve(dir) {
  if (servers.has(dir)) return servers.get(dir);
  const srv = http.createServer((req, res) => {
    let rel = decodeURIComponent(new URL(req.url, "http://x").pathname);
    if (rel.endsWith("/")) rel += "index.html";
    let file = path.join(dir, rel);
    if (!file.startsWith(path.resolve(dir))) { res.writeHead(403); return res.end(); }
    if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, "index.html");
    if (!fs.existsSync(file)) { res.writeHead(404); return res.end("not found"); }
    res.writeHead(200, { "Content-Type": MIME[path.extname(file).toLowerCase()] ?? "application/octet-stream" });
    fs.createReadStream(file).pipe(res);
  });
  await new Promise((r) => srv.listen(0, "127.0.0.1", r));
  const base = `http://127.0.0.1:${srv.address().port}`;
  servers.set(dir, base);
  srv.unref();
  return base;
}

const browser = await puppeteer.launch({ executablePath: CHROME, headless: "new", args: ["--hide-scrollbars", "--force-color-profile=srgb"] });
for (const j of jobs) {
  const page = await browser.newPage();
  const errors = [];
  page.on("response", (r) => r.status() === 404 && errors.push("404 " + r.url().replace(/^http:\/\/[^/]+/, "")));
  page.on("pageerror", (e) => errors.push(String(e).slice(0, 200)));
  
  try {
    const width = j.width ?? (j.mobile ? 390 : 1366);
    const height = j.height ?? (j.mobile ? 844 : 860);
    await page.setViewport({ width, height, deviceScaleFactor: j.mobile ? 2 : 1.5, isMobile: !!j.mobile, hasTouch: !!j.mobile });
    const base = await serve(j.dir);
    await page.goto(base + (j.path ?? "/"), { waitUntil: "networkidle0", timeout: 45000 });
    await page.evaluate(() => document.fonts.ready);
    for (const a of j.actions ?? []) {
      if (a.click) await page.click(a.click);
      else if (a.type) await page.type(a.type[0], a.type[1], { delay: 15 });
      else if (a.key) await page.keyboard.press(a.key);
      else if (a.select) await page.select(a.select[0], a.select[1]);
      else if (a.eval) await page.evaluate(a.eval);
      else if (a.wait) await new Promise((r) => setTimeout(r, a.wait));
      await new Promise((r) => setTimeout(r, 250));
    }
    await new Promise((r) => setTimeout(r, 400));
    const info = await page.evaluate(() => ({
      scrollW: document.documentElement.scrollWidth,
      clientW: document.documentElement.clientWidth,
      title: document.title,
    }));
    fs.mkdirSync(path.dirname(j.out), { recursive: true });
    await page.screenshot(j.out.endsWith(".jpg") ? { path: j.out, fullPage: !!j.fullPage, type: "jpeg", quality: 84 } : { path: j.out, fullPage: !!j.fullPage });
    let extra = "";
    if (j.read) extra = " read=" + JSON.stringify(await page.evaluate(j.read));
    console.log(`OK ${path.basename(j.out)} hscroll=${info.scrollW > info.clientW} errors=${errors.length}${errors.length ? " " + errors.slice(0, 3).join(" ; ") : ""}${extra}`);
  } catch (e) {
    console.log(`FAIL ${path.basename(j.out)} ${String(e).slice(0, 300)}`);
  }
  await page.close();
}
await browser.close();
process.exit(0);
