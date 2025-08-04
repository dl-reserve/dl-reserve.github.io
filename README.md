# Static Redirect Page for GitHub Pages

This is a lightweight client-side redirect solution for GitHub Pages with JS-based dynamic redirection and fallback support.

## How It Works

-   `index.html` uses JavaScript to fetch `redirect-config.json` and redirect the user
-   If JS fails or is disabled, it redirects using `<meta refresh>` or a fallback HTML page
-   Works on all modern and legacy browsers, including IE

## 🔁 Redirect URL Updater (`update-url.py`)

This script updates all external redirect URLs across your project files in one command, without affecting internal or fallback paths.

### 📂 Affected Files

-   `redirect-config.json`  
    → Updates the `"url"` field with the new redirect target.

-   `fallback.html`  
    → Updates:

    -   `<meta http-equiv="refresh" content="...">` (only if the URL is absolute `http(s)://`)
    -   `<a href="...">` (only absolute URLs)

-   `legacy-redirect.js`  
    → Updates the `DEFAULT_URL` variable if it's different.

---

### ⚙️ Usage

```bash
python update-url.py https://your-new-url.com/
```
