# Build Bros Studio: Lusion-based local preview

## Run on Windows

1. Right-click the ZIP, choose **Extract All**, then open the extracted folder.
2. You need Python 3 and a WebGL-capable browser such as Chrome or Edge. No pip or npm installs are required.
3. Double-click **Start Lusion Preview.cmd**. Leave the terminal window open.
4. Open http://127.0.0.1:8769/ in your browser. Don't double-click index.html: the JavaScript and 3D assets need a local HTTP server.

Open **Menu > About us** for the updated animated About page, or go straight to http://127.0.0.1:8769/about/. **Projects** opens the portfolio. The **Café Ecosystem** card opens its case study.

## If it does not start

- Open PowerShell inside the extracted folder and run `py -3 serve.py` or `python serve.py`.
- If port 8769 is already in use, stop the old preview with Ctrl+C in its terminal, then run the launcher again. If the old preview is still running from a different folder, it can show the wrong version.
- For a blank 3D scene, enable graphics acceleration in Chrome or Edge settings, restart the browser, and reload.
- Stop the server with Ctrl+C when finished.

## Where to edit

- dist/index.html: home
- dist/about/index.html: About
- dist/projects/index.html: Projects
- dist/cafe/index.html: Café Ecosystem case study
- dist/bb/: Build Bros branding, artwork, and CSS
- dist/_astro/ and dist/assets/: compiled site runtime and local media, models, and fonts
- serve.py: standard-library local server, bound to 127.0.0.1

This is a local, private design preview adapted from Lusion's public frontend. It includes Lusion's animation runtime and assets, not Lusion's original development repository or backend. Confirm rights for third-party code, fonts, models, audio, and other assets before public use. The Unseen preview is a separate project and is not included.

## Project film

On the home page, scroll to **Play film** and click the blue play button. The original Hopin prototype screens are used in the 21-second Brag film. The bundled video is local. Music: Sascha Ende, ende.app (CC BY 4.0), edited for length.
