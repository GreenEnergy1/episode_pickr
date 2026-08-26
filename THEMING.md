# Episode Pickr Theme Guide

Episode Pickr keeps its visual theme in `static/style.css`. The safest way to create a new look is to change the CSS variables first, then adjust component selectors only where the new palette needs more contrast.

## 1. Change the palette

Edit the `:root` variables near the top of `static/style.css`:

```css
:root {
  --night: #11152b;
  --night-soft: #1b2140;
  --screen: #f5f0d8;
  --ink: #18203a;
  --cyan: #5ce1e6;
  --pink: #ff5c8a;
  --yellow: #ffd447;
  --muted: #606985;
  --line: #b9b59e;
}
```

These variables control the main background, navigation, content surfaces, text, accents, muted text, and borders. Keep `--screen` and `--ink` high contrast because most cards, forms, lists, and buttons use them together.

## 2. Change fonts

The font import is at the top of `static/style.css`. `VT323` is the body font and `Press Start 2P` is used for headings and controls. Replace the Google Fonts import and the two font-family declarations if you want a different visual direction.

Avoid using a display font for long body copy. Keep body text readable, especially inside the mobile drawer and episode browser.

## 3. Style the navigation

The shared navigation lives in `templates/base.html` and uses these selectors:

- `.site-nav`: sticky top bar and desktop navigation background
- `.navbar-brand`: application name
- `.menu-toggle`: mobile hamburger button
- `.nav-drawer`: mobile drawer surface
- `.nav-actions .btn`: navigation actions
- `.nav-management`: separated admin/dev actions

The mobile drawer rules are inside the `@media (max-width: 768px)` block. Keep the drawer width, padding, and `z-index` stable so it remains usable below the sticky top bar.

## 4. Style content components

Common selectors include:

- `.card`, `.card-header`, and `.card-body` for framed content
- `.btn` for the shared pixel-style button treatment
- `.form-control` and `.form-select` for forms
- `.list-group-item` for shows, favorites, and history
- `.episode-links` and `.episode-link` for the expandable episode browser
- `.site-footer` for the centered footer

Change shared selectors when the adjustment should apply throughout the application. Add a page-specific class in the relevant template when only one screen needs a different treatment.

## 5. Preserve responsive behavior

The dashboard shortcut controls use Bootstrap's `d-none d-md-flex` classes and are hidden on mobile. Mobile users access those actions through the hamburger drawer. Do not remove the `.dashboard-controls` mobile rule unless you intentionally want duplicate navigation.

After theme changes, check the dashboard, favorites, history, picker, login, and management pages at both desktop and mobile widths. Confirm that text remains readable and buttons do not overflow their containers.

## 6. Run the app

Use the existing launcher so the local environment and dependencies are available:

```powershell
.\run.bat
```

Then open `http://127.0.0.1:5000/` and hard-refresh the page if the browser is serving an older stylesheet.
