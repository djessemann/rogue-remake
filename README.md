3 versions of the game live to play with.

**Netlify:** https://rogue-tribute.netlify.app/

**GitHub Pages:** https://djessemann.github.io/rogue-remake/

Both hosts serve the same site from `main`, with the Rogues Gallery portal at the root
linking to each version:

| | Netlify | GitHub Pages |
|---|---|---|
| Rogue Tribute | [/rogues-gallery/](https://rogue-tribute.netlify.app/rogues-gallery/) | [link](https://djessemann.github.io/rogue-remake/rogues-gallery/) |
| Rogue Tree | [/rogue-tree/](https://rogue-tribute.netlify.app/rogue-tree/) | [link](https://djessemann.github.io/rogue-remake/rogue-tree/) |
| Rogue Rift | [/dimensional-drift/](https://rogue-tribute.netlify.app/dimensional-drift/) | [link](https://djessemann.github.io/rogue-remake/dimensional-drift/) |

## Building

`npm run build:site` produces the full deployable site in `dist/`: it runs
the Vite build, renames `portal.html` to `index.html`, and copies the
pre-built `rogue-tree/` and `dimensional-drift/` directories in. Both
Netlify and the GitHub Pages workflow run this same command, so the two
deployments can't drift apart.

## Icons and share images

`python3 scripts/make-icons.py` regenerates the home-screen icons, web
manifest icons and social share images for the portal and each game.
