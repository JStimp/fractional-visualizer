"use strict";

const INCH_PER_MM = 1 / 25.4;
const MM_PER_INCH = 25.4;

const numberDrills = [
  ["#80", 0.0135], ["#79", 0.0145], ["#78", 0.0160], ["#77", 0.0180],
  ["#76", 0.0200], ["#75", 0.0210], ["#74", 0.0225], ["#73", 0.0240],
  ["#72", 0.0250], ["#71", 0.0260], ["#70", 0.0280], ["#69", 0.0292],
  ["#68", 0.0310], ["#67", 0.0320], ["#66", 0.0330], ["#65", 0.0350],
  ["#64", 0.0360], ["#63", 0.0370], ["#62", 0.0380], ["#61", 0.0390],
  ["#60", 0.0400], ["#59", 0.0410], ["#58", 0.0420], ["#57", 0.0430],
  ["#56", 0.0465], ["#55", 0.0520], ["#54", 0.0550], ["#53", 0.0595],
  ["#52", 0.0635], ["#51", 0.0670], ["#50", 0.0700], ["#49", 0.0730],
  ["#48", 0.0760], ["#47", 0.0785], ["#46", 0.0810], ["#45", 0.0820],
  ["#44", 0.0860], ["#43", 0.0890], ["#42", 0.0935], ["#41", 0.0960],
  ["#40", 0.0980], ["#39", 0.0995], ["#38", 0.1015], ["#37", 0.1040],
  ["#36", 0.1065], ["#35", 0.1100], ["#34", 0.1110], ["#33", 0.1130],
  ["#32", 0.1160], ["#31", 0.1200], ["#30", 0.1285], ["#29", 0.1360],
  ["#28", 0.1405], ["#27", 0.1440], ["#26", 0.1470], ["#25", 0.1495],
  ["#24", 0.1520], ["#23", 0.1540], ["#22", 0.1570], ["#21", 0.1590],
  ["#20", 0.1610], ["#19", 0.1660], ["#18", 0.1695], ["#17", 0.1730],
  ["#16", 0.1770], ["#15", 0.1800], ["#14", 0.1820], ["#13", 0.1850],
  ["#12", 0.1890], ["#11", 0.1910], ["#10", 0.1935], ["#9", 0.1960],
  ["#8", 0.1990], ["#7", 0.2010], ["#6", 0.2040], ["#5", 0.2055],
  ["#4", 0.2090], ["#3", 0.2130], ["#2", 0.2210], ["#1", 0.2280]
];

const letterDrills = [
  ["A", 0.2340], ["B", 0.2380], ["C", 0.2420], ["D", 0.2460],
  ["E", 0.2500], ["F", 0.2570], ["G", 0.2610], ["H", 0.2660],
  ["I", 0.2720], ["J", 0.2770], ["K", 0.2810], ["L", 0.2900],
  ["M", 0.2950], ["N", 0.3020], ["O", 0.3160], ["P", 0.3230],
  ["Q", 0.3320], ["R", 0.3390], ["S", 0.3480], ["T", 0.3580],
  ["U", 0.3680], ["V", 0.3770], ["W", 0.3860], ["X", 0.3970],
  ["Y", 0.4040], ["Z", 0.4130]
];

const threads = [
  { label: "#0-80 UNC", type: "inch", major: 0.0600, tpi: 80 },
  { label: "#1-64 UNC", type: "inch", major: 0.0730, tpi: 64 },
  { label: "#2-56 UNC", type: "inch", major: 0.0860, tpi: 56 },
  { label: "#3-48 UNC", type: "inch", major: 0.0990, tpi: 48 },
  { label: "#4-40 UNC", type: "inch", major: 0.1120, tpi: 40 },
  { label: "#5-40 UNC", type: "inch", major: 0.1250, tpi: 40 },
  { label: "#6-32 UNC", type: "inch", major: 0.1380, tpi: 32 },
  { label: "#8-32 UNC", type: "inch", major: 0.1640, tpi: 32 },
  { label: "#10-24 UNC", type: "inch", major: 0.1900, tpi: 24 },
  { label: "#10-32 UNF", type: "inch", major: 0.1900, tpi: 32 },
  { label: "1/4-20 UNC", type: "inch", major: 0.2500, tpi: 20 },
  { label: "1/4-28 UNF", type: "inch", major: 0.2500, tpi: 28 },
  { label: "5/16-18 UNC", type: "inch", major: 0.3125, tpi: 18 },
  { label: "5/16-24 UNF", type: "inch", major: 0.3125, tpi: 24 },
  { label: "3/8-16 UNC", type: "inch", major: 0.3750, tpi: 16 },
  { label: "3/8-24 UNF", type: "inch", major: 0.3750, tpi: 24 },
  { label: "7/16-14 UNC", type: "inch", major: 0.4375, tpi: 14 },
  { label: "7/16-20 UNF", type: "inch", major: 0.4375, tpi: 20 },
  { label: "1/2-13 UNC", type: "inch", major: 0.5000, tpi: 13 },
  { label: "1/2-20 UNF", type: "inch", major: 0.5000, tpi: 20 },
  { label: "M2 x 0.40", type: "metric", majorMm: 2.0, pitchMm: 0.40 },
  { label: "M2.5 x 0.45", type: "metric", majorMm: 2.5, pitchMm: 0.45 },
  { label: "M3 x 0.50", type: "metric", majorMm: 3.0, pitchMm: 0.50 },
  { label: "M4 x 0.70", type: "metric", majorMm: 4.0, pitchMm: 0.70 },
  { label: "M5 x 0.80", type: "metric", majorMm: 5.0, pitchMm: 0.80 },
  { label: "M6 x 1.00", type: "metric", majorMm: 6.0, pitchMm: 1.00 },
  { label: "M8 x 1.25", type: "metric", majorMm: 8.0, pitchMm: 1.25 },
  { label: "M10 x 1.50", type: "metric", majorMm: 10.0, pitchMm: 1.50 },
  { label: "M12 x 1.75", type: "metric", majorMm: 12.0, pitchMm: 1.75 }
];

const el = {
  measurement: document.getElementById("measurement"),
  unit: document.getElementById("unit"),
  denominator: document.getElementById("denominator"),
  rounding: document.getElementById("rounding"),
  fractionOutput: document.getElementById("fraction-output"),
  errorOutput: document.getElementById("error-output"),
  decimalOutput: document.getElementById("decimal-output"),
  metricOutput: document.getElementById("metric-output"),
  nearestDrillOutput: document.getElementById("nearest-drill-output"),
  statusOutput: document.getElementById("status-output"),
  rulerSpan: document.getElementById("ruler-span"),
  ruler: document.getElementById("ruler"),
  drillTable: document.getElementById("drill-table"),
  drillCount: document.getElementById("drill-count"),
  thread: document.getElementById("thread"),
  tapStatus: document.getElementById("tap-status"),
  tapMajor: document.getElementById("tap-major"),
  tapPitch: document.getElementById("tap-pitch"),
  tapDrill: document.getElementById("tap-drill"),
  tapNearest: document.getElementById("tap-nearest")
};

const drillCatalog = buildDrillCatalog();

function gcd(a, b) {
  let x = Math.abs(a);
  let y = Math.abs(b);
  while (y !== 0) {
    const t = y;
    y = x % y;
    x = t;
  }
  return x || 1;
}

function buildDrillCatalog() {
  const drills = [];

  for (let numerator = 1; numerator <= 64; numerator += 1) {
    const divisor = gcd(numerator, 64);
    const simpleNum = numerator / divisor;
    const simpleDen = 64 / divisor;
    const value = numerator / 64;
    drills.push({
      label: `${simpleNum}/${simpleDen}"`,
      type: "fractional",
      inches: value
    });
  }

  for (const [label, inches] of numberDrills) {
    drills.push({ label, type: "number", inches });
  }

  for (const [label, inches] of letterDrills) {
    drills.push({ label, type: "letter", inches });
  }

  for (let mm = 0.3; mm <= 13.0; mm = Math.round((mm + 0.1) * 10) / 10) {
    drills.push({
      label: `${mm.toFixed(1)} mm`,
      type: "metric",
      inches: mm * INCH_PER_MM
    });
  }

  return drills.sort((a, b) => a.inches - b.inches);
}

function parseMeasurement(raw, fallbackUnit) {
  const original = raw.trim();
  if (!original) {
    return { ok: false, message: "Enter a measurement." };
  }

  let text = original
    .toLowerCase()
    .replace(/["']/g, "")
    .replace(/\s+/g, " ")
    .trim();

  let unit = fallbackUnit;
  if (text.endsWith("mm")) {
    unit = "mm";
    text = text.slice(0, -2).trim();
  } else if (text.endsWith("in")) {
    unit = "in";
    text = text.slice(0, -2).trim();
  }

  text = text.replace(/^([+-]?\d+)-(\d+\/\d+)$/, "$1 $2");

  let value;
  if (text.includes("/")) {
    const parts = text.split(" ");
    if (parts.length > 2) {
      return { ok: false, message: "Use a value like 1 3/8 or 7/16." };
    }

    const whole = parts.length === 2 ? Number(parts[0]) : 0;
    const fractionText = parts.length === 2 ? parts[1] : parts[0];
    const fractionParts = fractionText.split("/");
    if (fractionParts.length !== 2) {
      return { ok: false, message: "Fraction needs one slash." };
    }

    const numerator = Number(fractionParts[0]);
    const denominator = Number(fractionParts[1]);
    if (!Number.isFinite(numerator) || !Number.isFinite(denominator) || denominator === 0) {
      return { ok: false, message: "Fraction contains an invalid number." };
    }

    const sign = whole < 0 ? -1 : 1;
    value = whole + sign * (numerator / denominator);
  } else {
    value = Number(text);
  }

  if (!Number.isFinite(value)) {
    return { ok: false, message: "Could not read that measurement." };
  }

  const inches = unit === "mm" ? value * INCH_PER_MM : value;
  if (inches < 0) {
    return { ok: false, message: "Use a positive measurement." };
  }

  return { ok: true, inches, sourceUnit: unit };
}

function fractionFor(value, denominator, roundingMode) {
  const whole = Math.floor(value);
  const remainder = value - whole;
  let numerator = remainder * denominator;

  if (roundingMode === "down") {
    numerator = Math.floor(numerator);
  } else if (roundingMode === "up") {
    numerator = Math.ceil(numerator);
  } else {
    numerator = Math.round(numerator);
  }

  if (numerator >= denominator) {
    return simplifyFraction(whole + 1, 0, denominator);
  }

  return simplifyFraction(whole, numerator, denominator);
}

function simplifyFraction(whole, numerator, denominator) {
  if (numerator === 0) {
    return {
      whole,
      numerator: 0,
      denominator,
      value: whole,
      label: `${whole}"`
    };
  }

  const divisor = gcd(numerator, denominator);
  const simpleNum = numerator / divisor;
  const simpleDen = denominator / divisor;
  const value = whole + simpleNum / simpleDen;
  const label = whole > 0 ? `${whole} ${simpleNum}/${simpleDen}"` : `${simpleNum}/${simpleDen}"`;
  return { whole, numerator: simpleNum, denominator: simpleDen, value, label };
}

function nearestDrills(value, limit = 8) {
  return drillCatalog
    .map((drill) => ({ ...drill, error: drill.inches - value }))
    .sort((a, b) => Math.abs(a.error) - Math.abs(b.error))
    .slice(0, limit);
}

function nearestDrill(value) {
  return nearestDrills(value, 1)[0] || null;
}

function decimal(value, places = 4) {
  return Number(value).toFixed(places);
}

function signedDecimal(value, places = 4) {
  const sign = value > 0 ? "+" : "";
  return `${sign}${decimal(value, places)}`;
}

function exactOrError(error) {
  const abs = Math.abs(error);
  if (abs < 0.000001) {
    return "exact";
  }
  return `${signedDecimal(error, 5)}" (${signedDecimal(error * MM_PER_INCH, 3)} mm)`;
}

function renderDrillRows(drills, target) {
  el.drillTable.innerHTML = "";
  for (const drill of drills) {
    const row = document.createElement("tr");
    const errorClass = Math.abs(drill.error) < 0.0005 ? "good" : "";
    row.innerHTML = `
      <td>${drill.label}</td>
      <td>${drill.type}</td>
      <td>${decimal(drill.inches, 4)}"</td>
      <td>${decimal(drill.inches * MM_PER_INCH, 3)} mm</td>
      <td class="${errorClass}">${exactOrError(drill.error)}</td>
    `;
    el.drillTable.appendChild(row);
  }
  el.drillCount.textContent = `${drills.length} closest to ${decimal(target, 4)}"`;
}

function drawRuler(value, denominator, fraction) {
  const canvas = el.ruler;
  const rect = canvas.getBoundingClientRect();
  const dpr = window.devicePixelRatio || 1;
  canvas.width = Math.max(1, Math.floor(rect.width * dpr));
  canvas.height = Math.max(1, Math.floor(rect.height * dpr));

  const ctx = canvas.getContext("2d");
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.clearRect(0, 0, rect.width, rect.height);

  const left = 36;
  const right = rect.width - 24;
  const top = 42;
  const base = rect.height - 58;
  const width = right - left;
  const fractionalPart = value % 1;

  ctx.fillStyle = "#fbfcfd";
  ctx.fillRect(0, 0, rect.width, rect.height);

  ctx.strokeStyle = "#17202a";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(left, base);
  ctx.lineTo(right, base);
  ctx.stroke();

  ctx.font = "12px Arial, Helvetica, sans-serif";
  ctx.textAlign = "center";
  ctx.textBaseline = "top";

  for (let tick = 0; tick <= denominator; tick += 1) {
    const x = left + (tick / denominator) * width;
    let length = 18;
    let lineWidth = 1;

    if (tick % denominator === 0) {
      length = 62;
      lineWidth = 2;
    } else if (tick % (denominator / 2) === 0) {
      length = 54;
      lineWidth = 2;
    } else if (tick % (denominator / 4) === 0) {
      length = 44;
      lineWidth = 1.5;
    } else if (tick % Math.max(1, denominator / 8) === 0) {
      length = 34;
    }

    ctx.strokeStyle = tick % Math.max(1, denominator / 8) === 0 ? "#17202a" : "#9aa7b2";
    ctx.lineWidth = lineWidth;
    ctx.beginPath();
    ctx.moveTo(x, base);
    ctx.lineTo(x, base - length);
    ctx.stroke();

    if (tick % Math.max(1, denominator / 8) === 0) {
      ctx.fillStyle = "#17202a";
      const label = tick === 0 ? "0" : tick === denominator ? "1" : simplifyFraction(0, tick, denominator).label.replace('"', "");
      ctx.fillText(label, x, base + 12);
    }
  }

  const markerX = left + fractionalPart * width;
  ctx.strokeStyle = "#b42318";
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(markerX, top);
  ctx.lineTo(markerX, base + 32);
  ctx.stroke();

  ctx.fillStyle = "#b42318";
  ctx.beginPath();
  ctx.moveTo(markerX, top - 3);
  ctx.lineTo(markerX - 8, top + 12);
  ctx.lineTo(markerX + 8, top + 12);
  ctx.closePath();
  ctx.fill();

  ctx.fillStyle = "#17202a";
  ctx.font = "700 14px Arial, Helvetica, sans-serif";
  ctx.textAlign = "left";
  ctx.textBaseline = "alphabetic";
  ctx.fillText(`${fraction.label}  |  ${decimal(value, 4)}"`, left, 24);

  const whole = Math.floor(value);
  el.rulerSpan.textContent = whole > 0 ? `showing fractional part after ${whole}"` : "fractional inch view";
}

function tapDrillValue(thread) {
  if (thread.type === "metric") {
    return {
      major: thread.majorMm * INCH_PER_MM,
      majorLabel: `${decimal(thread.majorMm, 2)} mm`,
      pitchLabel: `${decimal(thread.pitchMm, 2)} mm`,
      drill: (thread.majorMm - thread.pitchMm) * INCH_PER_MM
    };
  }

  return {
    major: thread.major,
    majorLabel: `${decimal(thread.major, 4)}"`,
    pitchLabel: `${thread.tpi} TPI`,
    drill: thread.major - (1 / thread.tpi)
  };
}

function renderTap() {
  const thread = threads[Number(el.thread.value)] || threads[0];
  const tap = tapDrillValue(thread);
  const nearest = nearestDrill(tap.drill);

  el.tapMajor.textContent = tap.majorLabel;
  el.tapPitch.textContent = tap.pitchLabel;
  el.tapDrill.textContent = `${decimal(tap.drill, 4)}" / ${decimal(tap.drill * MM_PER_INCH, 3)} mm`;
  el.tapNearest.textContent = nearest ? `${nearest.label} ${nearest.type} (${exactOrError(nearest.inches - tap.drill)})` : "No match";
  el.tapStatus.textContent = `${thread.label} tap drill estimate`;
}

function renderError(message) {
  el.fractionOutput.textContent = "--";
  el.errorOutput.textContent = message;
  el.errorOutput.className = "error";
  el.decimalOutput.textContent = "--";
  el.metricOutput.textContent = "--";
  el.nearestDrillOutput.textContent = "--";
  el.statusOutput.textContent = "Check input";
  el.drillTable.innerHTML = "";
  el.drillCount.textContent = "No measurement";
}

function render() {
  const parsed = parseMeasurement(el.measurement.value, el.unit.value);
  if (!parsed.ok) {
    renderError(parsed.message);
    return;
  }

  const maxDenominator = Number(el.denominator.value);
  const rounded = fractionFor(parsed.inches, maxDenominator, el.rounding.value);
  const error = rounded.value - parsed.inches;
  const drills = nearestDrills(parsed.inches, 8);
  const bestDrill = drills[0];

  el.fractionOutput.textContent = rounded.label;
  el.errorOutput.textContent = exactOrError(error);
  el.errorOutput.className = Math.abs(error) < 0.000001 ? "muted good" : "muted warn";
  el.decimalOutput.textContent = `${decimal(parsed.inches, 5)}"`;
  el.metricOutput.textContent = `${decimal(parsed.inches * MM_PER_INCH, 3)} mm`;
  el.nearestDrillOutput.textContent = bestDrill ? `${bestDrill.label} ${bestDrill.type}` : "No match";
  el.statusOutput.textContent = bestDrill ? `Drill error ${exactOrError(bestDrill.error)}` : "Ready";

  renderDrillRows(drills, parsed.inches);
  drawRuler(parsed.inches, maxDenominator, rounded);
}

function populateThreads() {
  threads.forEach((thread, index) => {
    const option = document.createElement("option");
    option.value = String(index);
    option.textContent = thread.label;
    el.thread.appendChild(option);
  });

  const quarterTwenty = threads.findIndex((thread) => thread.label === "1/4-20 UNC");
  el.thread.value = String(Math.max(0, quarterTwenty));
}

function bindEvents() {
  document.getElementById("controls").addEventListener("input", render);
  document.getElementById("controls").addEventListener("change", render);
  el.thread.addEventListener("change", renderTap);
  window.addEventListener("resize", render);
}

populateThreads();
bindEvents();
render();
renderTap();
