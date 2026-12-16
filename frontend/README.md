# Bike Configurator frontend

The frontend is a single-page application built with Vue 3 and Vite. It provides
the bike configurator interface, including bike component, accessory, and
basket tabs, user login, and language and theme controls.

## Requirements

- Node.js `^20.19.0` or `>=22.12.0` (required by the locked Vite 7 version)
- npm
- The backend API running at `http://localhost:8000` for API-backed features

## Install

From the frontend directory, install the exact dependency versions recorded in
`package-lock.json`:

```bash
cd frontend
npm ci
```

Vue is already included in the project dependencies, along with Vue's Vite
plugin. There is no need to run `npm create vue` or install Vue separately to
work on this app.

To add a runtime package, use:

```bash
npm install <package-name>
```

For a development-only package, use:

```bash
npm install --save-dev <package-name>
```

Commit the corresponding `package.json` and `package-lock.json` changes, and
use `npm ci` for clean or automated installs.

## Run the application

Start the backend separately. See the [backend setup guide](../backend/README.md).
Then, from `frontend/`, run:

```bash
npm run dev
```

Vite prints the local development URL, usually <http://localhost:5173/>.
The development server proxies requests beginning with `/api` to
`http://localhost:8000`; change the proxy target in `vite.config.js` if the
backend runs elsewhere.

## Available scripts

| Command | Description |
| --- | --- |
| `npm run dev` | Start Vite's development server with hot module replacement. |
| `npm run build` | Create the production bundle in `dist/`. |
| `npm run preview` | Preview the production build locally after building. |
| `npm run lint` | Run ESLint with `--fix`; this command may modify files. |
| `npm run format` | Format files under `src/` with Prettier. |

There is currently no frontend test script in `package.json`.

## Vue development tips

- Components are Vue Single-File Components (`.vue`) and generally use
  `<script setup>` and the Composition API.
- Shared application state and API actions are organized in Pinia stores under
  `src/stores/`.
- Translations are managed with Vue I18n. The locale files are in
  `src/assets/i18n/`; German is the default locale and English is the fallback.
- Use the `@/` alias to import from `src/`, for example
  `import { useBikeTypeStore } from '@/stores/biketype'`.
- Install the **Vue - Official** VS Code extension (formerly Volar). Disable
  Vetur if it is installed, to avoid conflicting Vue language features.

For Vue-specific help, see the [Vue documentation](https://vuejs.org/guide/).
For Vite configuration and features, see the
[Vite documentation](https://vite.dev/guide/).

## Project structure

- `src/App.vue` assembles the configurator tabs and modal dialogs.
- `src/components/` contains the Vue interface components, grouped by feature.
- `src/stores/` contains Pinia state and API actions.
- `src/assets/i18n/` contains supported translations.
- `src/assets/` contains shared styles and image assets.
- `vite.config.js` configures the Vue plugin, `@` alias, optional Vue DevTools,
  and backend API proxy.
- `index.html` is the Vite page entry point.

Vue DevTools can optionally be enabled for the Vite development server with:

```bash
VITE_ENABLE_VUE_DEVTOOLS=true npm run dev
```

The accessory interface is present, but its store currently calls legacy
`/api/accessory-categories/` and `/api/accessory-types/` endpoints. The backend
uses the bike-type/accessory-component/part hierarchy; align those API calls
before relying on accessory operations end-to-end.

## Production build

Build the static frontend bundle with:

```bash
npm run build
```

The generated files are written to `dist/`. Production hosting must also route
the frontend's `/api` requests to the backend; the Vite development proxy is
for local development.
