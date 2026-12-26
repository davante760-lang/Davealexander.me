# Dave Alexander — Enterprise AE Portfolio

Dave Alexander’s interview portfolio, built with React, Vite, and Tailwind CSS. It includes career experience, performance highlights, a downloadable resume, and ten linked deal stories.

Live site: [davealexander.me](https://davealexander.me/)

## Run locally

Use Node.js 22.12 or newer:

```sh
npm ci
npm run dev
```

## Build and verify

```sh
npm run build
node --test server.test.js
node server.js
```

The production server serves only files from `dist/` and provides `/health`. It listens on Railway's `PORT`, or port 3000 locally.

## Deploy

Push to `main` in `davante760-lang/Davealexander.me`. Railway builds with the two-stage Dockerfile and serves the compiled site. `railway.json` sets the production command and health check.

## Update deal stories

Card details live in `src/data/dealCards.js`. Story content lives in the story modules under `src/data/`, collected by `dealStories.js`. `src/components/DealStory.jsx` provides the shared page layout.

Each story has an HTML entry under `deals/<slug>/index.html` for its page title and sharing description. Keep these metadata descriptions in sync when changing a story. Vite discovers the entries during the build, and the server supports the clean `/deals/<slug>/` URLs.

## Link previews

All HTML entries include static Open Graph and Twitter metadata with canonical URLs on `https://davealexander.me`. The shared 1200 × 630 image is `public/social/dave-alexander-enterprise-v3.png`; its editable vector source is `design/share-card.svg`. It intentionally uses evergreen wording rather than performance statistics. When replacing the artwork, use a new image filename in every HTML entry and also refresh `public/og.png`, which is retained for older preview references. Browser and Apple touch icons live in `public/`.

## Update the resume

The downloadable PDF is authored by `scripts/render-resume.py`. Run it locally with Python and ReportLab, then render and visually inspect both PDF pages before committing the updated `public/DaveAlexanderResume.pdf`. It is not run during the production build.

The December 26, 2026 reconciliation includes $1,173,319.49 credited Netradyne ARR: $1,157,148.49 from seven original customer wins plus $16,171 in expansions. The assigned ramp target is $635,000; the fully ramped annual comparison is $1.27M. Keep original-win average deal size separate from expansion-inclusive attainment. Samsara deal counts and Applied/EZLynx average deal sizes use Dave’s confirmed career figures; retain approximate wording for rounded values.
