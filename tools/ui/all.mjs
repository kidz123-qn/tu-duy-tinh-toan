// Chạy toàn bộ kiểm thử giao diện, lần lượt từng kịch bản, rồi in bảng tổng kết.
//   node tools/ui/all.mjs            mọi kịch bản (khoảng 5 phút)
//   node tools/ui/all.mjs quick      bỏ hai kịch bản dài (quét 413 bài, chờ gọi quay lại)
//   node tools/ui/all.mjs shell rong chỉ các kịch bản nêu tên
// Mỗi kịch bản chạy trên máy chủ thử riêng (cổng 8765) với dữ liệu tạm; tiến độ thật không bị đụng tới.

import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import os from "node:os";
import path from "node:path";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const SOUND = { UI_FRESH: "1", CHROME_FLAGS: "--autoplay-policy=no-user-gesture-required" };
const TESTS = [
  { name: "shell", env: {} },
  { name: "screens", env: { UI_FRESH: "1" } },
  { name: "motion", env: { UI_FRESH: "1" } },
  { name: "perf", env: { UI_FRESH: "1" } },
  { name: "rong", env: { UI_FRESH: "1" } },   // cần bài 1 chưa đạt
  { name: "pomodoro", env: SOUND },
  { name: "sounds", env: SOUND },
  { name: "rong-sweep", env: {}, slow: true },
  { name: "callback", env: SOUND, slow: true },
];

const args = process.argv.slice(2);
const pick = args.includes("quick") ? TESTS.filter((t) => !t.slow)
  : args.length ? TESTS.filter((t) => args.includes(t.name)) : TESTS;
const out = path.join(os.tmpdir(), "tdtt-ui-shots");
const results = [];
for (const t of pick) {
  console.log("\n=== " + t.name);
  const started = Date.now();
  const r = spawnSync(process.execPath, [path.join(HERE, "run.mjs"), path.join(HERE, "tests", t.name + ".mjs"), out],
    { env: { ...process.env, ...t.env }, encoding: "utf-8" });
  const text = (r.stdout || "") + (r.stderr || "");
  const oks = (text.match(/^ {2}ok:/gm) || []).length;
  // In gọn: chỉ dòng lỗi và nhật ký trình duyệt; dòng "ok" chỉ đếm.
  for (const line of text.split("\n")) if (line.trim() && !line.startsWith("  ok:")) console.log(line);
  results.push({ name: t.name, ok: r.status === 0, oks, sec: Math.round((Date.now() - started) / 1000) });
}
console.log("\n--- Tổng kết ---");
for (const r of results) console.log((r.ok ? "ĐẠT   " : "LỖI   ") + r.name.padEnd(12) + String(r.oks).padStart(3) + " phép kiểm, " + r.sec + " giây");
process.exit(results.every((r) => r.ok) ? 0 : 1);
