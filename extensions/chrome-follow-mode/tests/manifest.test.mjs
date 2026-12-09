import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const manifest = JSON.parse(
  await readFile(new URL("../manifest.json", import.meta.url), "utf8")
);

test("manifest is MV3 and uses only temporary active-tab access", () => {
  assert.equal(manifest.manifest_version, 3);
  assert.equal(manifest.minimum_chrome_version, "116");
  assert.deepEqual(
    [...manifest.permissions].sort(),
    ["activeTab", "scripting", "sidePanel"].sort()
  );
  assert.equal("host_permissions" in manifest, false);
  assert.equal("content_scripts" in manifest, false);
});

test("extension does not declare cookies, history, downloads or broad tab access", () => {
  const forbidden = ["cookies", "history", "downloads", "tabs", "webRequest"];
  for (const permission of forbidden) {
    assert.equal(manifest.permissions.includes(permission), false);
  }
});
