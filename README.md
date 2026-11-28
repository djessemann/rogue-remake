3 versions of the game live to play with.

**Live site:** https://djessemann.github.io/rogue-remake/

The Rogues Gallery portal at the root links to each version:

| Game | Link |
|---|---|
| Rogue Tribute | https://djessemann.github.io/rogue-remake/rogue-tribute/ |
| Rogue Tree | https://djessemann.github.io/rogue-remake/rogue-tree/ |
| Rogue Rift | https://djessemann.github.io/rogue-remake/dimensional-drift/ |

## Building

`npm run build:site` produces the full deployable site in `dist/`: it runs
the Vite build, renames `portal.html` to `index.html`, and copies the
pre-built `rogue-tree/` and `dimensional-drift/` directories in. The GitHub
Pages workflow runs this command on every push to `main`.

## Icons and share images

`python3 scripts/make-icons.py` regenerates the home-screen icons, web
manifest icons and social share images for the portal and each game.
