import { defineConfig } from "vitest/config";
import { playwright } from "@vitest/browser-playwright";

// Visual regression tests: the component fixture page (test/components.html)
// is screenshotted per section in a light and a dark chromium instance.
// Baselines live in test/__image_snapshots__/; update with `npm run test:vrt:update`.
export default defineConfig({
  test: {
    include: ["test/**/*.test.ts"],
    browser: {
      enabled: true,
      headless: true,
      instances: [
        {
          browser: "chromium",
          name: "light",
          provider: playwright({
            contextOptions: { colorScheme: "light", viewport: { width: 960, height: 1400 }, reducedMotion: "reduce" },
          }),
        },
        {
          browser: "chromium",
          name: "dark",
          provider: playwright({
            contextOptions: { colorScheme: "dark", viewport: { width: 960, height: 1400 }, reducedMotion: "reduce" },
          }),
        },
      ],
    },
  },
});
