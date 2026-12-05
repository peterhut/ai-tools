# Viewer and verifier maintenance

For observable theme behavior and the generated artifact's verification steps, see the [HTML explorer guide](html-explorer.md).

## Theming contract

- Define colours, shadows, and grid lines once per theme in `:root` (light) and `:root[data-theme="dark"]`. Set dark `data-theme` on `<html>` with an inline head script before first paint. The Theme control updates it. Apply `prefers-color-scheme` changes only in automatic mode and keep theme values in the two palette blocks.
- Set `color-scheme` from `data-theme` so native controls match the selected theme.
- Source every renderer colour and font from `palette()`, which reads CSS custom properties at render time. This applies to Cytoscape styles, generated SVG node cards, and Mermaid configuration. Use Mermaid's `theme: 'base'` with `themeVariables` derived from the palette.
- Define change colours in the same light and dark palette blocks as evidence colours. In comparison mode, give change colours precedence and keep inferred and conflict glyphs visible.
- Re-render the active view after each theme change to reread the palette. Preserve search text, collapsed boundaries, and selection. Add light and dark values together for new visual states and convey their meaning without relying on colour alone.

## Regression checks

When changing the viewer or verifier, run the generation, explorer, interaction, and delivery suites. From the skill's `scripts` directory run `npm ci`, `npx playwright install chromium`, then `npm test`. The repository's Architecture views workflow runs these suites on Ubuntu.

The explorer suite uses `--regression-controls` to exercise layouts, reset, filters, and themes. Restore the initial theme after exercising the theme controls. The other browser suites cover selection, collapse, navigation, dragging, mobile controls, exports, and dependency failures.
