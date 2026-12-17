// Usage: IMAGG_API_KEY=... node upload.mjs picture.png
import { readFile } from "node:fs/promises";
import { basename } from "node:path";

const path = process.argv[2];
if (path === undefined || process.env.IMAGG_API_KEY === undefined) {
  console.error("Usage: IMAGG_API_KEY=... node upload.mjs <image>");
  process.exit(1);
}

const form = new FormData();
form.set("image", new Blob([await readFile(path)]), basename(path));

const response = await fetch("https://api.imagg.cc/v1/images", {
  body: form,
  headers: { Authorization: `Bearer ${process.env.IMAGG_API_KEY}` },
  method: "POST",
});
const body = await response.json();
if (!response.ok) {
  console.error(body?.error?.message ?? `Upload failed with HTTP ${response.status}`);
  process.exit(1);
}
console.log(body.data.url);
