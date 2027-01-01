# The Grimoire — Cinematic Developer Portfolio

A standalone React + Vite + TypeScript + Tailwind CSS + Framer Motion developer portfolio website for **Mirza Abuzar Baig**, inspired by the dark medieval-fantasy atmosphere of *Black Clover*.

Completely separate from the GitHub profile README at the repository root.

## Local Development

```bash
npm install
npm run dev
```

## Production Build

```bash
npm run build
npm run preview
```

## Configuration

All personal copy, skills, quest projects, journey chapters, and optional email contact live in [`src/data/portfolio.ts`](src/data/portfolio.ts).

To enable a direct email button on the Contact page, set `contactEmail`:

```ts
contactEmail: 'your.verified@email.com',
```

## Features

- **Cinematic Opening Grimoire Intro** with 3D cover flip, five-leaf clover reveal, emerald energy wave, `"EVERY DEVELOPER HAS A GRIMOIRE."`, Skip button, `sessionStorage` dismissal, and replay button.
- **Original Synthesized Audio** via Web Audio API (off by default, zero external audio assets).
- **Reduced Motion Support** honoring system `prefers-reduced-motion` plus an in-nav toggle.
- **Interactive Arsenal Spellbook** with smooth page-flip transitions and no fabricated skill percentages.
- **Custom Illustrated Quests** (VOYA AI, Agentic RAG Schedule Assistant, FoodForAll) with hover overlays and expandable dossier modals.
- **Live GitHub Integration** with automatic fallback to [`src/data/telemetry.ts`](src/data/telemetry.ts).
- **Deploy-Ready** for Vercel (`vercel.json`) and Netlify (`netlify.toml`).

## Deployment

### Vercel
1. Import the `grimoire-portfolio` directory as a Vercel project.
2. Build command: `npm run build` · Output directory: `dist`.

### Netlify
1. Set base directory to `grimoire-portfolio`.
2. Build command: `npm run build` · Publish directory: `dist`.
