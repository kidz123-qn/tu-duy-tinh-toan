// Chạy một kịch bản kiểm thử giao diện trên Chrome không màn hình, với máy chủ riêng và dữ liệu riêng.
//
//   node tools/ui/run.mjs tools/ui/shots.mjs            chụp các màn hình chính vào tools/ui/out/
//   node tools/ui/run.mjs <kịch-bản.mjs> [thư-mục-ảnh]
//
// Kịch bản là một mô-đun `export default async (page) => { ... }`; địa chỉ trang nằm ở process.env.BASE.
// Máy chủ thử chạy ở cổng 8765 với --data-dir là thư mục tạm chứa BẢN SAO tiến độ:
// tệp data/progress.json thật không bao giờ bị ghi.
//
// Biến môi trường: CHROME (đường dẫn chrome.exe), UI_PORT (mặc định 8765),
// CHROME_FLAGS (cờ bổ sung, cách nhau bằng dấu cách), UI_FRESH=1 (bắt đầu với tiến độ trống),
// UI_STATIC=<thư mục> (phục vụ thư mục tĩnh thay cho server.py, dùng cho bản Android mobile/www).

import { spawn, spawnSync } from "node:child_process";
import { mkdirSync, mkdtempSync, writeFileSync, rmSync, copyFileSync, existsSync, readFileSync, statSync } from "node:fs";
import http from "node:http";
import { fileURLToPath, pathToFileURL } from "node:url";
import os from "node:os";
import path from "node:path";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, "..", "..");
const script = process.argv[2];
if (!script) {
  console.error("Cách dùng: node tools/ui/run.mjs <kịch-bản.mjs> [thư-mục-ảnh]");
  process.exit(2);
}
const OUT = path.resolve(process.argv[3] || process.env.SHOT_DIR || path.join(HERE, "out"));
const PORT = Number(process.env.UI_PORT || 8765);
const DEBUG_PORT = 9333;
const CHROME = process.env.CHROME || "C:/Program Files/Google/Chrome/Application/chrome.exe";
const BASE = `http://127.0.0.1:${PORT}/`;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const tmp = mkdtempSync(path.join(os.tmpdir(), "tdtt-ui-"));
const dataDir = path.join(tmp, "data");
mkdirSync(dataDir, { recursive: true });
mkdirSync(OUT, { recursive: true });
const realProgress = path.join(ROOT, "data", "progress.json");
if (!process.env.UI_FRESH && existsSync(realProgress)) copyFileSync(realProgress, path.join(dataDir, "progress.json"));

const py = (args, opts = {}) => ({ cmd: "python", args: ["server.py", "--port", String(PORT), "--data-dir", dataDir, ...args], opts: { cwd: ROOT, env: { ...process.env, PYTHONIOENCODING: "utf-8" }, ...opts } });

let server = null;
let chrome = null;
let staticServer = null;

const MIME = {
  ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8",
  ".json": "application/json", ".svg": "image/svg+xml", ".ttf": "font/ttf", ".wasm": "application/wasm",
  ".zip": "application/zip", ".py": "text/plain; charset=utf-8", ".png": "image/png",
};

async function startStatic(dir) {
  staticServer = http.createServer((req, res) => {
    let rel = decodeURIComponent(new URL(req.url, BASE).pathname);
    if (rel === "/") rel = "/index.html";
    const file = path.join(dir, rel);
    if (!file.startsWith(dir) || !existsSync(file) || !statSync(file).isFile()) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { "Content-Type": MIME[path.extname(file)] || "application/octet-stream", "Cache-Control": "no-store" });
    res.end(readFileSync(file));
  });
  await new Promise((r) => staticServer.listen(PORT, "127.0.0.1", r));
}

async function startServer() {
  if (process.env.UI_STATIC) return startStatic(path.resolve(process.env.UI_STATIC));
  const { cmd, args, opts } = py(["--no-browser"], { stdio: "ignore" });
  server = spawn(cmd, args, opts);
  for (let i = 0; i < 100; i++) {
    try {
      if ((await fetch(BASE)).ok) return;
    } catch (e) { /* chưa sẵn sàng */ }
    await sleep(200);
  }
  throw new Error("Máy chủ thử không khởi động được ở cổng " + PORT);
}

function stopServer() {
  if (staticServer) { staticServer.close(); return; }
  // Python của Microsoft Store chạy qua một trình khởi chạy trung gian, nên dừng bằng lệnh --stop cho chắc.
  const { cmd, args, opts } = py(["--stop"], { stdio: "ignore" });
  spawnSync(cmd, args, opts);
  if (server) server.kill();
}

async function debugTarget() {
  for (let i = 0; i < 50; i++) {
    try {
      const list = await (await fetch(`http://127.0.0.1:${DEBUG_PORT}/json`)).json();
      const page = list.find((t) => t.type === "page");
      if (page) return page.webSocketDebuggerUrl;
    } catch (e) { /* chưa sẵn sàng */ }
    await sleep(200);
  }
  throw new Error("Chrome không khởi động được");
}

let code = 0;
const logs = [];
try {
  await startServer();
  chrome = spawn(CHROME, [
    "--headless=new", "--remote-debugging-port=" + DEBUG_PORT, "--user-data-dir=" + path.join(tmp, "chrome"),
    "--no-first-run", "--no-default-browser-check", "--disable-extensions", "--hide-scrollbars=false",
    "--window-size=1440,900", ...(process.env.CHROME_FLAGS ? process.env.CHROME_FLAGS.split(" ") : []), "about:blank",
  ], { stdio: "ignore" });

  const ws = new WebSocket(await debugTarget());
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  let seq = 0;
  const pending = new Map();
  ws.onmessage = (ev) => {
    const msg = JSON.parse(ev.data);
    if (msg.id && pending.has(msg.id)) {
      const { res, rej } = pending.get(msg.id);
      pending.delete(msg.id);
      msg.error ? rej(new Error(msg.error.message)) : res(msg.result);
    } else if (msg.method === "Runtime.consoleAPICalled" && ["error", "warning"].includes(msg.params.type)) {
      logs.push("[console." + msg.params.type + "] " + msg.params.args.map((a) => a.value ?? a.description ?? "").join(" "));
    } else if (msg.method === "Runtime.exceptionThrown") {
      const d = msg.params.exceptionDetails;
      logs.push("[exception] " + (d.exception?.description || d.text) + " @" + (d.url || "") + ":" + d.lineNumber);
    } else if (msg.method === "Log.entryAdded" && msg.params.entry.level === "error") {
      logs.push("[log] " + msg.params.entry.text + " " + (msg.params.entry.url || ""));
    }
  };
  const send = (method, params = {}) => new Promise((res, rej) => {
    const id = ++seq;
    pending.set(id, { res, rej });
    ws.send(JSON.stringify({ id, method, params }));
  });
  await send("Runtime.enable");
  await send("Page.enable");
  await send("Log.enable");

  const page = {
    base: BASE,
    out: OUT,
    logs,
    sleep,
    send,
    async size(w, h) { await send("Emulation.setDeviceMetricsOverride", { width: w, height: h, deviceScaleFactor: 1, mobile: false }); },
    /** Giả lập cài đặt hệ điều hành, ví dụ media({ "prefers-reduced-motion": "reduce" }). */
    async media(features) { await send("Emulation.setEmulatedMedia", { features: Object.entries(features).map(([name, value]) => ({ name, value })) }); },
    async goto(url, wait = 900) { await send("Page.navigate", { url }); await sleep(wait); },
    async eval(expr) {
      const r = await send("Runtime.evaluate", { expression: expr, awaitPromise: true, returnByValue: true });
      if (r.exceptionDetails) throw new Error("eval: " + (r.exceptionDetails.exception?.description || r.exceptionDetails.text));
      return r.result.value;
    },
    async shot(name, full = false) {
      let clip;
      if (full) {
        const m = await send("Page.getLayoutMetrics");
        clip = { x: 0, y: 0, width: m.cssContentSize.width, height: Math.min(m.cssContentSize.height, 6000), scale: 1 };
      }
      const r = await send("Page.captureScreenshot", { format: "png", captureBeyondViewport: !!full, clip });
      const file = path.join(OUT, name + ".png");
      writeFileSync(file, Buffer.from(r.data, "base64"));
      return file;
    },
    async click(selector, nth = 0) {
      const ok = await page.eval(`(() => { const el = document.querySelectorAll(${JSON.stringify(selector)})[${nth}]; if (!el) return false; el.scrollIntoView({block: "center"}); el.click(); return true; })()`);
      if (!ok) throw new Error("Không thấy phần tử: " + selector + " [" + nth + "]");
      await sleep(150);
    },
    /** Bấm chuột thật vào giữa phần tử (khác click(): sự kiện có detail = 1 như người dùng bấm, và có pointerdown). */
    async mouseClick(selector, nth = 0) {
      const pt = await page.eval(`(() => { const el = document.querySelectorAll(${JSON.stringify(selector)})[${nth}]; if (!el) return null; el.scrollIntoView({block: "center"}); const r = el.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; })()`);
      if (!pt) throw new Error("Không thấy phần tử: " + selector + " [" + nth + "]");
      await page.mouseAt(pt.x, pt.y);
    },
    async mouseAt(x, y) {
      await send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y });
      await send("Input.dispatchMouseEvent", { type: "mousePressed", x, y, button: "left", clickCount: 1 });
      await send("Input.dispatchMouseEvent", { type: "mouseReleased", x, y, button: "left", clickCount: 1 });
      await sleep(30);
    },
    async clickText(selector, text) {
      const ok = await page.eval(`(() => { const el = [...document.querySelectorAll(${JSON.stringify(selector)})].find(e => e.textContent.includes(${JSON.stringify(text)})); if (!el) return false; el.scrollIntoView({block: "center"}); el.click(); return true; })()`);
      if (!ok) throw new Error("Không thấy '" + text + "' trong " + selector);
      await sleep(150);
    },
    async key(key, mods = 0) {
      const map = { Enter: 13, Tab: 9, Backspace: 8, Escape: 27 };
      const codeNum = map[key] || key.toUpperCase().charCodeAt(0);
      const base = { key, windowsVirtualKeyCode: codeNum, modifiers: mods, text: key.length === 1 ? key : key === "Enter" ? "\r" : undefined };
      await send("Input.dispatchKeyEvent", { type: "keyDown", ...base });
      await send("Input.dispatchKeyEvent", { type: "keyUp", ...base });
      await sleep(60);
    },
    async type(text) { await send("Input.insertText", { text }); await sleep(60); },
  };

  process.env.BASE = BASE;
  const mod = await import(pathToFileURL(path.resolve(script)).href);
  await mod.default(page);
  ws.close();
} catch (err) {
  console.error("TEST FAILED:", err.message);
  code = 1;
}
if (logs.length) {
  console.log("--- nhật ký trình duyệt ---");
  for (const l of logs) console.log(l);
}
if (chrome) chrome.kill();
stopServer();
await sleep(400);
try { rmSync(tmp, { recursive: true, force: true }); } catch (e) { /* tệp đang bị khoá: hệ điều hành sẽ dọn thư mục tạm */ }
process.exit(code);
