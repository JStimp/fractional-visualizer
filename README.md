# Fractional Visualizer

A self-contained fractional-inch, drill-size, and tap-drill visualizer for shop and maker workflows.

The app is intentionally built as plain HTML, CSS, and JavaScript. It does not use a package manager, CDN, build step, or online assets, so cloning the repository is enough to run it on another computer.

## Run

Open `index.html` directly in any modern browser.

You can also serve the folder locally with Python:

```powershell
python tools/serve.py
```

Then open the URL printed in the terminal.

## What It Does

- Converts fractions, decimals, and millimeters.
- Rounds to common fractional denominators up to 128.
- Shows the nearest fractional, number, letter, and metric drill sizes.
- Includes a tap-drill helper for common inch and metric threads.
- Draws a live fractional ruler for the current value.

## Input Examples

- `7/16`
- `1 3/8`
- `0.4375`
- `11.1125mm`

## Verify

The repository includes no-dependency integrity checks:

```powershell
python -m unittest discover tests
```

## Notes

Tap-drill values are practical approximations based on common shop formulas. Verify against your tooling, material, and a current machinist reference for production-critical work.
