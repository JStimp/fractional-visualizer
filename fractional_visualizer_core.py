"""Core measurement logic for Fractional Visualizer."""

from __future__ import annotations

from dataclasses import dataclass
import math
import re


INCH_PER_MM = 1 / 25.4
MM_PER_INCH = 25.4


@dataclass(frozen=True)
class Drill:
    label: str
    kind: str
    inches: float


@dataclass(frozen=True)
class DrillMatch:
    label: str
    kind: str
    inches: float
    error: float


@dataclass(frozen=True)
class FractionResult:
    whole: int
    numerator: int
    denominator: int
    value: float
    label: str


@dataclass(frozen=True)
class ThreadSize:
    label: str
    kind: str
    major: float | None = None
    tpi: int | None = None
    major_mm: float | None = None
    pitch_mm: float | None = None


@dataclass(frozen=True)
class TapDrill:
    major: float
    major_label: str
    pitch_label: str
    drill: float


NUMBER_DRILLS: tuple[tuple[str, float], ...] = (
    ("#80", 0.0135), ("#79", 0.0145), ("#78", 0.0160), ("#77", 0.0180),
    ("#76", 0.0200), ("#75", 0.0210), ("#74", 0.0225), ("#73", 0.0240),
    ("#72", 0.0250), ("#71", 0.0260), ("#70", 0.0280), ("#69", 0.0292),
    ("#68", 0.0310), ("#67", 0.0320), ("#66", 0.0330), ("#65", 0.0350),
    ("#64", 0.0360), ("#63", 0.0370), ("#62", 0.0380), ("#61", 0.0390),
    ("#60", 0.0400), ("#59", 0.0410), ("#58", 0.0420), ("#57", 0.0430),
    ("#56", 0.0465), ("#55", 0.0520), ("#54", 0.0550), ("#53", 0.0595),
    ("#52", 0.0635), ("#51", 0.0670), ("#50", 0.0700), ("#49", 0.0730),
    ("#48", 0.0760), ("#47", 0.0785), ("#46", 0.0810), ("#45", 0.0820),
    ("#44", 0.0860), ("#43", 0.0890), ("#42", 0.0935), ("#41", 0.0960),
    ("#40", 0.0980), ("#39", 0.0995), ("#38", 0.1015), ("#37", 0.1040),
    ("#36", 0.1065), ("#35", 0.1100), ("#34", 0.1110), ("#33", 0.1130),
    ("#32", 0.1160), ("#31", 0.1200), ("#30", 0.1285), ("#29", 0.1360),
    ("#28", 0.1405), ("#27", 0.1440), ("#26", 0.1470), ("#25", 0.1495),
    ("#24", 0.1520), ("#23", 0.1540), ("#22", 0.1570), ("#21", 0.1590),
    ("#20", 0.1610), ("#19", 0.1660), ("#18", 0.1695), ("#17", 0.1730),
    ("#16", 0.1770), ("#15", 0.1800), ("#14", 0.1820), ("#13", 0.1850),
    ("#12", 0.1890), ("#11", 0.1910), ("#10", 0.1935), ("#9", 0.1960),
    ("#8", 0.1990), ("#7", 0.2010), ("#6", 0.2040), ("#5", 0.2055),
    ("#4", 0.2090), ("#3", 0.2130), ("#2", 0.2210), ("#1", 0.2280),
)


LETTER_DRILLS: tuple[tuple[str, float], ...] = (
    ("A", 0.2340), ("B", 0.2380), ("C", 0.2420), ("D", 0.2460),
    ("E", 0.2500), ("F", 0.2570), ("G", 0.2610), ("H", 0.2660),
    ("I", 0.2720), ("J", 0.2770), ("K", 0.2810), ("L", 0.2900),
    ("M", 0.2950), ("N", 0.3020), ("O", 0.3160), ("P", 0.3230),
    ("Q", 0.3320), ("R", 0.3390), ("S", 0.3480), ("T", 0.3580),
    ("U", 0.3680), ("V", 0.3770), ("W", 0.3860), ("X", 0.3970),
    ("Y", 0.4040), ("Z", 0.4130),
)


THREADS: tuple[ThreadSize, ...] = (
    ThreadSize("#0-80 UNC", "inch", major=0.0600, tpi=80),
    ThreadSize("#1-64 UNC", "inch", major=0.0730, tpi=64),
    ThreadSize("#2-56 UNC", "inch", major=0.0860, tpi=56),
    ThreadSize("#3-48 UNC", "inch", major=0.0990, tpi=48),
    ThreadSize("#4-40 UNC", "inch", major=0.1120, tpi=40),
    ThreadSize("#5-40 UNC", "inch", major=0.1250, tpi=40),
    ThreadSize("#6-32 UNC", "inch", major=0.1380, tpi=32),
    ThreadSize("#8-32 UNC", "inch", major=0.1640, tpi=32),
    ThreadSize("#10-24 UNC", "inch", major=0.1900, tpi=24),
    ThreadSize("#10-32 UNF", "inch", major=0.1900, tpi=32),
    ThreadSize("1/4-20 UNC", "inch", major=0.2500, tpi=20),
    ThreadSize("1/4-28 UNF", "inch", major=0.2500, tpi=28),
    ThreadSize("5/16-18 UNC", "inch", major=0.3125, tpi=18),
    ThreadSize("5/16-24 UNF", "inch", major=0.3125, tpi=24),
    ThreadSize("3/8-16 UNC", "inch", major=0.3750, tpi=16),
    ThreadSize("3/8-24 UNF", "inch", major=0.3750, tpi=24),
    ThreadSize("7/16-14 UNC", "inch", major=0.4375, tpi=14),
    ThreadSize("7/16-20 UNF", "inch", major=0.4375, tpi=20),
    ThreadSize("1/2-13 UNC", "inch", major=0.5000, tpi=13),
    ThreadSize("1/2-20 UNF", "inch", major=0.5000, tpi=20),
    ThreadSize("M2 x 0.40", "metric", major_mm=2.0, pitch_mm=0.40),
    ThreadSize("M2.5 x 0.45", "metric", major_mm=2.5, pitch_mm=0.45),
    ThreadSize("M3 x 0.50", "metric", major_mm=3.0, pitch_mm=0.50),
    ThreadSize("M4 x 0.70", "metric", major_mm=4.0, pitch_mm=0.70),
    ThreadSize("M5 x 0.80", "metric", major_mm=5.0, pitch_mm=0.80),
    ThreadSize("M6 x 1.00", "metric", major_mm=6.0, pitch_mm=1.00),
    ThreadSize("M8 x 1.25", "metric", major_mm=8.0, pitch_mm=1.25),
    ThreadSize("M10 x 1.50", "metric", major_mm=10.0, pitch_mm=1.50),
    ThreadSize("M12 x 1.75", "metric", major_mm=12.0, pitch_mm=1.75),
)


def build_drill_catalog() -> tuple[Drill, ...]:
    drills: list[Drill] = []

    for numerator in range(1, 65):
        divisor = math.gcd(numerator, 64)
        simple_num = numerator // divisor
        simple_den = 64 // divisor
        drills.append(Drill(f'{simple_num}/{simple_den}"', "fractional", numerator / 64))

    drills.extend(Drill(label, "number", inches) for label, inches in NUMBER_DRILLS)
    drills.extend(Drill(label, "letter", inches) for label, inches in LETTER_DRILLS)

    for tenths in range(3, 131):
        mm = tenths / 10
        drills.append(Drill(f"{mm:.1f} mm", "metric", mm * INCH_PER_MM))

    return tuple(sorted(drills, key=lambda drill: drill.inches))


DRILL_CATALOG = build_drill_catalog()


def parse_measurement(raw: str, fallback_unit: str = "in") -> float:
    text = raw.strip().lower()
    if not text:
        raise ValueError("Enter a measurement.")

    text = text.replace('"', "").replace("'", "").replace(",", "")
    text = re.sub(r"\s+", " ", text).strip()
    unit = fallback_unit

    unit_patterns = (
        ("millimeters", "mm"),
        ("millimeter", "mm"),
        ("mm", "mm"),
        ("inches", "in"),
        ("inch", "in"),
        ("in", "in"),
    )
    for suffix, parsed_unit in unit_patterns:
        if text.endswith(suffix):
            unit = parsed_unit
            text = text[: -len(suffix)].strip()
            break

    text = re.sub(r"^([+-]?\d+)-(\d+/\d+)$", r"\1 \2", text)

    if "/" in text:
        parts = text.split(" ")
        if len(parts) > 2:
            raise ValueError("Use a value like 1 3/8 or 7/16.")

        whole = int(parts[0]) if len(parts) == 2 else 0
        fraction_text = parts[1] if len(parts) == 2 else parts[0]
        fraction_parts = fraction_text.split("/")
        if len(fraction_parts) != 2:
            raise ValueError("Fraction needs one slash.")

        numerator = int(fraction_parts[0])
        denominator = int(fraction_parts[1])
        if denominator == 0:
            raise ValueError("Fraction denominator cannot be zero.")

        sign = -1 if whole < 0 else 1
        value = whole + sign * (numerator / denominator)
    else:
        try:
            value = float(text)
        except ValueError as error:
            raise ValueError("Could not read that measurement.") from error

    inches = value * INCH_PER_MM if unit == "mm" else value
    if inches < 0:
        raise ValueError("Use a positive measurement.")
    return inches


def simplify_fraction(whole: int, numerator: int, denominator: int) -> FractionResult:
    if numerator == 0:
        return FractionResult(whole, 0, denominator, float(whole), f'{whole}"')

    divisor = math.gcd(numerator, denominator)
    simple_num = numerator // divisor
    simple_den = denominator // divisor
    value = whole + simple_num / simple_den
    label = f'{whole} {simple_num}/{simple_den}"' if whole else f'{simple_num}/{simple_den}"'
    return FractionResult(whole, simple_num, simple_den, value, label)


def fraction_for(value: float, denominator: int, rounding_mode: str = "nearest") -> FractionResult:
    whole = math.floor(value)
    remainder = value - whole
    scaled = remainder * denominator

    if rounding_mode == "down":
        numerator = math.floor(scaled)
    elif rounding_mode == "up":
        numerator = math.ceil(scaled)
    else:
        numerator = round(scaled)

    if numerator >= denominator:
        return simplify_fraction(whole + 1, 0, denominator)

    return simplify_fraction(whole, int(numerator), denominator)


def nearest_drills(value: float, limit: int = 8) -> tuple[DrillMatch, ...]:
    matches = [
        DrillMatch(drill.label, drill.kind, drill.inches, drill.inches - value)
        for drill in DRILL_CATALOG
    ]
    return tuple(sorted(matches, key=lambda match: abs(match.error))[:limit])


def nearest_drill(value: float) -> DrillMatch:
    return nearest_drills(value, 1)[0]


def tap_drill_value(thread: ThreadSize) -> TapDrill:
    if thread.kind == "metric":
        if thread.major_mm is None or thread.pitch_mm is None:
            raise ValueError("Metric thread is missing major size or pitch.")
        return TapDrill(
            major=thread.major_mm * INCH_PER_MM,
            major_label=f"{thread.major_mm:.2f} mm",
            pitch_label=f"{thread.pitch_mm:.2f} mm",
            drill=(thread.major_mm - thread.pitch_mm) * INCH_PER_MM,
        )

    if thread.major is None or thread.tpi is None:
        raise ValueError("Inch thread is missing major size or TPI.")
    return TapDrill(
        major=thread.major,
        major_label=f'{thread.major:.4f}"',
        pitch_label=f"{thread.tpi} TPI",
        drill=thread.major - (1 / thread.tpi),
    )


def format_error(error: float) -> str:
    if abs(error) < 0.000001:
        return "exact"
    sign = "+" if error > 0 else ""
    metric_error = error * MM_PER_INCH
    metric_sign = "+" if metric_error > 0 else ""
    return f'{sign}{error:.5f}" ({metric_sign}{metric_error:.3f} mm)'
