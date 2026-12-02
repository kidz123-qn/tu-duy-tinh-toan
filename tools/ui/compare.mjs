// So hai thư mục ảnh chụp: báo ảnh nào giống hệt, ảnh nào khác (so theo nội dung tệp).
//   node tools/ui/compare.mjs <thư-mục-trước> <thư-mục-sau>
// Dùng khi một thay đổi được kỳ vọng là KHÔNG đổi hình thức (tách tệp, dọn mã).

import { readdirSync, readFileSync, existsSync } from "node:fs";
import { createHash } from "node:crypto";
import path from "node:path";

const [a, b] = process.argv.slice(2);
if (!a || !b) {
  console.error("Cách dùng: node tools/ui/compare.mjs <thư-mục-trước> <thư-mục-sau>");
  process.exit(2);
}
const hash = (file) => createHash("sha1").update(readFileSync(file)).digest("hex");
let same = 0;
const diff = [];
for (const name of readdirSync(a).filter((n) => n.endsWith(".png")).sort()) {
  const other = path.join(b, name);
  if (!existsSync(other)) diff.push(name + " (thiếu ở thư mục sau)");
  else if (hash(path.join(a, name)) === hash(other)) same++;
  else diff.push(name);
}
console.log(`Giống hệt: ${same} ảnh. Khác: ${diff.length} ảnh.`);
for (const d of diff) console.log("  khác: " + d);
process.exit(diff.length ? 1 : 0);
