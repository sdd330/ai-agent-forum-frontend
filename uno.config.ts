import { defineConfig, presetUno, presetAttributify, presetIcons } from "unocss";

export default defineConfig({
  presets: [
    presetUno(),
    presetAttributify(),
    presetIcons({
      scale: 1.2,
      cdn: "https://esm.sh/",
    }),
  ],
  theme: {
    colors: {
      accent: "#6366f1",
      bg: "#0a0a0f",
      card: "#12121a",
      border: "#1e1e2e",
      text: "#e2e2e2",
      muted: "#8888a0",
    },
  },
});
