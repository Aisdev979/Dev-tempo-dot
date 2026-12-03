# CJ UI Kit

A reusable FSCSS component library for building consistent user interfaces with less repetitive styling.

Created for Challenge 008, Track 3.

## Components

- Buttons: primary, secondary, outline, ghost, danger, small and large.
- Cards: standard, interactive and statistics.
- Badges: success, warning, danger, info and neutral.
- Alerts: success, warning, danger and info.
- Form inputs: reusable input field.
- Avatars: customizable avatar size.

## Design Tokens

Reusable variables for colours, backgrounds, text, borders, border radius and shadows.

## Project Structure

cj-ui-kit/
├── module/
│   ├── cj-ui-kit.fscss
│   └── cj-ui-kit.css
├── example/
│   ├── example.fscss
│   ├── style.css
│   ├── index.html
│   ├── docs.css
│   ├── docs.js
│   └── cj-profile.png
└── README.md

## Usage

Import the components you need:

@import((
  cj-button,
  cj-primary,
  cj-outline,
  cj-card,
  cj-badge,
  cj-alert,
  cj-input,
  cj-avatar
) from "../module/cj-ui-kit.fscss")

## Compilation

From the project root:

fscss module/cj-ui-kit.fscss module/cj-ui-kit.css

For the example:

cd example
fscss example.fscss style.css

Open example/index.html in a browser.

## Author

CJ-Tech17
