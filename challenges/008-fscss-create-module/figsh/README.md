# Challenge 008 – Alert Module (Figsh)

**Track:** 3 – Create your own simple FSCSS module library  
**Level:** 6

## What it solves
A reusable, themeable Alert / Notification system with:
- Design tokens
- Base component
- 5 semantic variants (info, success, warning, danger, neutral)
- Clean structure using only `@define` + `@use`

## Structure
```
figsh/
├── alerts.fscss      ← the module (import this)
└── example/
    ├── index.html
    └── demo.fscss
```

## How to use

```css
@import((
  alert-root,
  alert-base,
  alert-info,
  alert-success,
  alert-warning,
  alert-danger,
  alert-neutral
) from "alerts.fscss")

@alert-root()
@alert-base()
@alert-info()
@alert-success()
/* ... */
```

Then in HTML:

```html
<div class="alert alert-success">
  <span class="alert-icon">✓</span>
  <div class="alert-content">
    <div class="alert-title">Success</div>
    Message here
  </div>
</div>
```

## Design decisions
- Tokens live in `@alert-root` so consumers can override colors easily
- Every variant is a separate `@define` so you can import only what you need
- Selector parameters make the module flexible (you can target any class)
- No external dependencies – pure FSCSS → CSS

Built for Dev-tempo Challenge 008.
