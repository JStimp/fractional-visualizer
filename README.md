# Fractional Visualizer

A self-contained desktop fractional-inch, drill-size, and tap-drill visualizer for shop and maker workflows.

The app is built with Python and Tkinter from the standard library. It does not use a package manager, browser runtime, CDN, build step, or online assets.

## Run

Install Python 3.10 or newer, then run:

```powershell
python fractional_visualizer.py
```

On Windows, you can also run or double-click:

```powershell
.\run_windows.bat
```

## What It Does

- Converts fractions, decimals, and millimeters.
- Rounds to common fractional denominators up to 128.
- Shows the nearest fractional, number, letter, and metric drill sizes.
- Includes a tap-drill helper for common inch and metric threads.
- Draws a live fractional ruler for the current value.
- Opens as a normal desktop window instead of a browser page.

## Input Examples

- `7/16`
- `1 3/8`
- `0.4375`
- `11.1125mm`

## Verify

The repository includes no-dependency checks:

```powershell
python -m unittest discover tests
```

## Notes

Tap-drill values are practical approximations based on common shop formulas. Verify against your tooling, material, and a current machinist reference for production-critical work.
