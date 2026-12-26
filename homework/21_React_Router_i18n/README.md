# Multi Language Course Platform

Requires Node.js 22.12+ (or Node.js 24).

```sh
npm ci
npm run dev
```

Open the local URL printed by Vite.

```sh
npm run build
npm run preview
```

The application runs locally; it uses no backend or API keys. For a production deployment, configure the web server to serve `index.html` for unknown paths so BrowserRouter deep links work. Application data is held in memory and resets when the page is refreshed.
