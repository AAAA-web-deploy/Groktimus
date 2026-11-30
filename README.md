# Groktimus Live — $GROKLIVE
Complete static, responsive fan-meme website. HTML, CSS and vanilla JavaScript; no framework, build step, backend, dependencies, API keys or CDN required. All supplied production assets are included in `assets/`.

## Run locally
1. Extract the ZIP and open the `Groktimus_Live_Website` folder.
2. Double-click `index.html` for a quick offline preview, or use Node.js 18+ to serve it locally:
   ```sh
   npm run dev
   ```
3. Open http://localhost:3000. No npm install is required. Stop with Ctrl+C.

## Configure before publication
Edit `js/config.js`: network (currently Ethereum, planned; change if necessary), totalSupply, tax, contractAddress, project X/Telegram, buy and chart links. Supply and tax intentionally remain unconfirmed, and the address is `Coming Soon`. Do not enter sample addresses. Once a syntactically valid EVM address is configured, the copy button becomes enabled, and configured buy/chart links appear. Syntax validation does not establish contract legitimacy; verify independently. Social links appear only when configured. Only HTTPS destinations are accepted. Update the original and archived source links if necessary; also update fallback HTML links in index.html if changing those sources. For production SEO, change og:image to an absolute deployed URL and add your canonical URL.

## Deploy (GitHub Pages or static hosting)
Upload the contents of this folder to your repository root, not an extra nested directory. In GitHub Pages settings select Deploy from a branch, main and /(root). The included `.nojekyll` allows static files to be served without processing. Relative paths also support subdirectory deployment. A custom domain, token deployment and account/social setup are not performed by this project. The local Node server is a development convenience, not a production web server.

## Source layout
- `index.html`: hero, origin, concept, gallery, broadcast, tokenomics, how-to and community sections.
- `css/style.css`: full-width responsive design, pinned navigation, red/black/white style, animated particles, energy paths, token and glow; reduced-motion support.
- `js/config.js`: editable token and link configuration.
- `js/main.js`: navigation, active section, gallery, slideshow toggle, lightbox, keyboard controls, configuration and clipboard.
- `assets/`: full production artwork and manifest, including optional source assets and asset-library preview. `11_reference/` is reference artwork only, not displayed by the site.
- `previews/`: actual offline Chromium screenshots.
- `tests/`: optional QA script and results. The script embeds local assets for offline rendering; requires Python and Playwright with Chromium installed. Clipboard is mocked in the launch simulation. Syntax checks: `npm run check`.

## Known limitations and editorial notes
There was no approved full-page website mockup, so the layout is an original implementation based on the approved branding and available artwork, not a pixel-identical recreation. The production asset manifest identifies the existing cutout limitations, source crops and stylized vector illustrations; the main hero uses the composite to avoid cutout artifacts. Artwork is fictional fan imagery, not product footage or celebrity endorsement. The editorial source summary follows the supplied source notes; it is not an authenticated X screenshot, and the external post was not independently reverified during this build. No livestream date or token launch is claimed. Verify source and any deployment details before publishing. Browser environment blocked URL navigation, so browser QA used inline rendering of the same files with asset data URLs and a mocked clipboard for the configured-address test; real deployment and clipboard behavior on the hosting origin still require a smoke test.
