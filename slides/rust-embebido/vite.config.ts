import { defineConfig } from 'vite'
import { viteSingleFile } from 'vite-plugin-singlefile'

// Bundles the whole deck — JS, CSS, fonts, images — into one self-contained
// dist/index.html, so it can be presented with no network at all.
export default defineConfig({
  plugins: [
    {
      // Slidev sets output.manualChunks, which rollup refuses to combine with
      // the inlineDynamicImports that single-file bundling needs. Slidev applies
      // its config after ours, so drop the option at the rollup level.
      name: 'drop-manual-chunks',
      enforce: 'post',
      outputOptions(options) {
        delete options.manualChunks
        return options
      },
    },
    viteSingleFile({ removeViteModuleLoader: true }),
  ],
  build: {
    assetsInlineLimit: 100 * 1024 * 1024,
    cssCodeSplit: false,
    chunkSizeWarningLimit: 100 * 1024,
  },
})
