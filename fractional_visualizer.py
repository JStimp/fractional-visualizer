"""Desktop window for Fractional Visualizer."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from fractional_visualizer_core import (
    MM_PER_INCH,
    THREADS,
    format_error,
    fraction_for,
    nearest_drill,
    nearest_drills,
    parse_measurement,
    simplify_fraction,
    tap_drill_value,
)


COLORS = {
    "bg": "#f5f7f8",
    "panel": "#ffffff",
    "panel_soft": "#eef5f2",
    "ink": "#17202a",
    "muted": "#63707c",
    "line": "#d6dde3",
    "accent": "#0f766e",
    "accent_dark": "#0b5d57",
    "warn": "#a8551b",
    "error": "#b42318",
}


class FractionalVisualizer(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Fractional Visualizer")
        self.geometry("1060x740")
        self.minsize(880, 640)
        self.configure(bg=COLORS["bg"])

        self.measurement_var = tk.StringVar(value="7/16")
        self.unit_var = tk.StringVar(value="in")
        self.denominator_var = tk.StringVar(value="64")
        self.rounding_var = tk.StringVar(value="nearest")
        self.thread_var = tk.StringVar(value="1/4-20 UNC")

        self.current_inches = 7 / 16
        self.current_denominator = 64
        self.current_fraction = fraction_for(self.current_inches, 64)

        self._configure_style()
        self._build_layout()
        self._bind_events()
        self.render()
        self.render_tap()

    def _configure_style(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(".", font=("Segoe UI", 10), background=COLORS["bg"], foreground=COLORS["ink"])
        style.configure("Panel.TFrame", background=COLORS["panel"], relief="flat")
        style.configure("Soft.TFrame", background=COLORS["panel_soft"], relief="flat")
        style.configure("Label.TLabel", background=COLORS["panel"], foreground=COLORS["ink"])
        style.configure("Muted.TLabel", background=COLORS["panel"], foreground=COLORS["muted"])
        style.configure("SoftMuted.TLabel", background=COLORS["panel_soft"], foreground=COLORS["muted"])
        style.configure("SoftValue.TLabel", background=COLORS["panel_soft"], foreground=COLORS["ink"])
        style.configure("Title.TLabel", background=COLORS["panel"], foreground=COLORS["ink"], font=("Segoe UI", 34, "bold"))
        style.configure("Eyebrow.TLabel", background=COLORS["panel"], foreground=COLORS["accent_dark"], font=("Segoe UI", 9, "bold"))
        style.configure("PanelTitle.TLabel", background=COLORS["panel"], foreground=COLORS["ink"], font=("Segoe UI", 12, "bold"))
        style.configure("LargeResult.TLabel", background=COLORS["panel_soft"], foreground=COLORS["ink"], font=("Segoe UI", 34, "bold"))
        style.configure("Value.TLabel", background=COLORS["panel"], foreground=COLORS["ink"], font=("Segoe UI", 11, "bold"))
        style.configure("Error.TLabel", background=COLORS["panel_soft"], foreground=COLORS["error"])
        style.configure("Warn.TLabel", background=COLORS["panel_soft"], foreground=COLORS["warn"])
        style.configure("Good.TLabel", background=COLORS["panel_soft"], foreground=COLORS["accent_dark"])
        style.configure("TEntry", fieldbackground="#ffffff", bordercolor="#b8c3cc", lightcolor=COLORS["accent"], darkcolor="#b8c3cc")
        style.configure("TCombobox", fieldbackground="#ffffff", bordercolor="#b8c3cc", arrowcolor=COLORS["ink"])
        style.configure("Treeview", rowheight=28, background="#ffffff", fieldbackground="#ffffff", foreground=COLORS["ink"])
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"), foreground=COLORS["muted"])

    def _build_layout(self) -> None:
        self.columnconfigure(0, weight=1)
        self.rowconfigure(2, weight=1)

        control = tk.Frame(self, bg=COLORS["panel"], highlightthickness=1, highlightbackground=COLORS["line"])
        control.grid(row=0, column=0, sticky="ew", padx=18, pady=(18, 0))
        control.columnconfigure(1, weight=1)

        title_block = tk.Frame(control, bg=COLORS["panel"])
        title_block.grid(row=0, column=0, sticky="w", padx=18, pady=18)
        ttk.Label(title_block, text="SHOP MEASUREMENT TOOL", style="Eyebrow.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(title_block, text="Fractional\nVisualizer", style="Title.TLabel").grid(row=1, column=0, sticky="w")

        fields = tk.Frame(control, bg=COLORS["panel"])
        fields.grid(row=0, column=1, sticky="ew", padx=(4, 18), pady=18)
        fields.columnconfigure(0, weight=2)
        fields.columnconfigure(1, weight=1)
        fields.columnconfigure(2, weight=1)
        fields.columnconfigure(3, weight=1)

        self.measurement_entry = self._field(fields, "Measurement", self.measurement_var, 0, values=None)
        self._combo_field(fields, "Unit", self.unit_var, 1, ("in", "mm"))
        self._combo_field(fields, "Denominator", self.denominator_var, 2, ("16", "32", "64", "128"))
        self._combo_field(fields, "Round", self.rounding_var, 3, ("nearest", "down", "up"))
        ttk.Label(fields, text="Fractions, decimals, or millimeters", style="Muted.TLabel").grid(row=2, column=0, sticky="w", padx=(0, 10), pady=(2, 0))

        results = tk.Frame(self, bg=COLORS["panel_soft"], highlightthickness=1, highlightbackground=COLORS["line"])
        results.grid(row=1, column=0, sticky="ew", padx=18)
        results.columnconfigure(0, minsize=280)
        for column in range(1, 5):
            results.columnconfigure(column, weight=1)

        self.fraction_label = ttk.Label(results, text='7/16"', style="LargeResult.TLabel")
        self.error_label = ttk.Label(results, text="exact", style="Good.TLabel")
        ttk.Label(results, text="NEAREST FRACTION", style="SoftMuted.TLabel").grid(row=0, column=0, sticky="w", padx=18, pady=(16, 0))
        self.fraction_label.grid(row=1, column=0, sticky="w", padx=18)
        self.error_label.grid(row=2, column=0, sticky="w", padx=18, pady=(0, 16))

        self.decimal_label = self._summary_value(results, "DECIMAL INCH", 1)
        self.metric_label = self._summary_value(results, "MILLIMETERS", 2)
        self.drill_label = self._summary_value(results, "NEAREST DRILL", 3)
        self.status_label = self._summary_value(results, "STATUS", 4)

        workspace = tk.Frame(self, bg=COLORS["bg"])
        workspace.grid(row=2, column=0, sticky="nsew", padx=18, pady=16)
        workspace.columnconfigure(0, weight=3)
        workspace.columnconfigure(1, weight=1)
        workspace.rowconfigure(0, weight=1)
        workspace.rowconfigure(1, weight=1)

        ruler_panel = self._panel(workspace)
        ruler_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 8), pady=(0, 8))
        ruler_panel.rowconfigure(1, weight=1)
        ruler_panel.columnconfigure(0, weight=1)
        self._panel_heading(ruler_panel, "Ruler", "fractional inch view")
        self.ruler_canvas = tk.Canvas(ruler_panel, bg="#fbfcfd", highlightthickness=1, highlightbackground=COLORS["line"])
        self.ruler_canvas.grid(row=1, column=0, sticky="nsew", padx=16, pady=(0, 16))

        tap_panel = self._panel(workspace)
        tap_panel.grid(row=0, column=1, sticky="nsew", padx=(8, 0), pady=(0, 8))
        tap_panel.columnconfigure(1, weight=1)
        self.tap_hint = self._panel_heading(tap_panel, "Tap Drill", "Common thread helper")
        ttk.Label(tap_panel, text="THREAD", style="Muted.TLabel").grid(row=1, column=0, sticky="w", padx=16, pady=(0, 8))
        self.thread_combo = ttk.Combobox(tap_panel, textvariable=self.thread_var, state="readonly", values=[thread.label for thread in THREADS])
        self.thread_combo.grid(row=1, column=1, sticky="ew", padx=(0, 16), pady=(0, 8))
        self.tap_major = self._tap_value(tap_panel, "MAJOR SIZE", 2, 0)
        self.tap_pitch = self._tap_value(tap_panel, "PITCH", 2, 1)
        self.tap_drill = self._tap_value(tap_panel, "TAP DRILL", 3, 0)
        self.tap_nearest = self._tap_value(tap_panel, "NEAREST STOCK DRILL", 3, 1)

        table_panel = self._panel(workspace)
        table_panel.grid(row=1, column=0, columnspan=2, sticky="nsew", pady=(8, 0))
        table_panel.rowconfigure(1, weight=1)
        table_panel.columnconfigure(0, weight=1)
        self.table_hint = self._panel_heading(table_panel, "Closest Drill Sizes", "ranked by absolute error")
        columns = ("drill", "kind", "decimal", "metric", "error")
        self.drill_table = ttk.Treeview(table_panel, columns=columns, show="headings", height=8)
        headings = {
            "drill": "Drill",
            "kind": "Type",
            "decimal": "Decimal",
            "metric": "Metric",
            "error": "Error",
        }
        widths = {"drill": 130, "kind": 110, "decimal": 120, "metric": 120, "error": 210}
        for column in columns:
            self.drill_table.heading(column, text=headings[column])
            self.drill_table.column(column, width=widths[column], anchor="w", stretch=True)
        y_scroll = ttk.Scrollbar(table_panel, orient="vertical", command=self.drill_table.yview)
        self.drill_table.configure(yscrollcommand=y_scroll.set)
        self.drill_table.grid(row=1, column=0, sticky="nsew", padx=(16, 0), pady=(0, 16))
        y_scroll.grid(row=1, column=1, sticky="ns", padx=(0, 16), pady=(0, 16))

    def _field(self, parent: tk.Widget, label: str, variable: tk.StringVar, column: int, values: tuple[str, ...] | None) -> ttk.Entry:
        ttk.Label(parent, text=label.upper(), style="Muted.TLabel").grid(row=0, column=column, sticky="w", padx=(0, 10))
        entry = ttk.Entry(parent, textvariable=variable)
        entry.grid(row=1, column=column, sticky="ew", padx=(0, 10), pady=(6, 0), ipady=7)
        return entry

    def _combo_field(self, parent: tk.Widget, label: str, variable: tk.StringVar, column: int, values: tuple[str, ...]) -> ttk.Combobox:
        ttk.Label(parent, text=label.upper(), style="Muted.TLabel").grid(row=0, column=column, sticky="w", padx=(0, 10))
        combo = ttk.Combobox(parent, textvariable=variable, values=values, state="readonly")
        combo.grid(row=1, column=column, sticky="ew", padx=(0, 10), pady=(6, 0), ipady=7)
        return combo

    def _summary_value(self, parent: tk.Widget, label: str, column: int) -> ttk.Label:
        ttk.Label(parent, text=label, style="SoftMuted.TLabel").grid(row=0, column=column, sticky="w", padx=12, pady=(18, 0))
        value = ttk.Label(parent, text="Ready", style="SoftValue.TLabel", font=("Segoe UI", 10, "bold"))
        value.grid(row=1, column=column, rowspan=2, sticky="nw", padx=12, pady=(7, 18))
        return value

    def _panel(self, parent: tk.Widget) -> tk.Frame:
        return tk.Frame(parent, bg=COLORS["panel"], highlightthickness=1, highlightbackground=COLORS["line"])

    def _panel_heading(self, parent: tk.Widget, title: str, hint: str) -> ttk.Label:
        heading = tk.Frame(parent, bg=COLORS["panel"])
        heading.grid(row=0, column=0, columnspan=2, sticky="ew", padx=16, pady=(14, 12))
        heading.columnconfigure(0, weight=1)
        ttk.Label(heading, text=title, style="PanelTitle.TLabel").grid(row=0, column=0, sticky="w")
        hint_label = ttk.Label(heading, text=hint, style="Muted.TLabel")
        hint_label.grid(row=0, column=1, sticky="e")
        return hint_label

    def _tap_value(self, parent: tk.Widget, label: str, row: int, column: int) -> ttk.Label:
        cell = tk.Frame(parent, bg=COLORS["panel"])
        cell.grid(row=row, column=column, sticky="nw", padx=16, pady=(10, 4))
        ttk.Label(cell, text=label, style="Muted.TLabel").grid(row=0, column=0, sticky="w")
        value = ttk.Label(cell, text="--", style="Value.TLabel", wraplength=190, justify="left")
        value.grid(row=1, column=0, sticky="w", pady=(3, 0))
        return value

    def _bind_events(self) -> None:
        for variable in (self.measurement_var, self.unit_var, self.denominator_var, self.rounding_var):
            variable.trace_add("write", lambda *_args: self.render())
        self.thread_var.trace_add("write", lambda *_args: self.render_tap())
        self.ruler_canvas.bind("<Configure>", lambda _event: self.draw_ruler())

    def render(self) -> None:
        try:
            inches = parse_measurement(self.measurement_var.get(), self.unit_var.get())
            denominator = int(self.denominator_var.get())
            rounded = fraction_for(inches, denominator, self.rounding_var.get())
        except ValueError as error:
            self.render_error(str(error))
            return

        self.current_inches = inches
        self.current_denominator = denominator
        self.current_fraction = rounded

        error = rounded.value - inches
        drills = nearest_drills(inches)
        best = drills[0]

        self.fraction_label.configure(text=rounded.label)
        self.error_label.configure(text=format_error(error), style="Good.TLabel" if abs(error) < 0.000001 else "Warn.TLabel")
        self.decimal_label.configure(text=f'{inches:.5f}"')
        self.metric_label.configure(text=f"{inches * MM_PER_INCH:.3f} mm")
        self.drill_label.configure(text=f"{best.label} {best.kind}")
        self.status_label.configure(text=f"Drill error {format_error(best.error)}")

        self.drill_table.delete(*self.drill_table.get_children())
        for drill in drills:
            self.drill_table.insert(
                "",
                "end",
                values=(
                    drill.label,
                    drill.kind,
                    f'{drill.inches:.4f}"',
                    f"{drill.inches * MM_PER_INCH:.3f} mm",
                    format_error(drill.error),
                ),
            )
        self.table_hint.configure(text=f'{len(drills)} closest to {inches:.4f}"')
        self.draw_ruler()

    def render_error(self, message: str) -> None:
        self.fraction_label.configure(text="--")
        self.error_label.configure(text=message, style="Error.TLabel")
        self.decimal_label.configure(text="--")
        self.metric_label.configure(text="--")
        self.drill_label.configure(text="--")
        self.status_label.configure(text="Check input")
        self.drill_table.delete(*self.drill_table.get_children())

    def render_tap(self) -> None:
        label = self.thread_var.get()
        thread = next((candidate for candidate in THREADS if candidate.label == label), THREADS[0])
        tap = tap_drill_value(thread)
        nearest = nearest_drill(tap.drill)
        self.tap_major.configure(text=tap.major_label)
        self.tap_pitch.configure(text=tap.pitch_label)
        self.tap_drill.configure(text=f'{tap.drill:.4f}" / {tap.drill * MM_PER_INCH:.3f} mm')
        self.tap_nearest.configure(text=f"{nearest.label} {nearest.kind}\n({format_error(nearest.error)})")
        self.tap_hint.configure(text=f"{thread.label} tap drill estimate")

    def draw_ruler(self) -> None:
        canvas = self.ruler_canvas
        width = max(canvas.winfo_width(), 420)
        height = max(canvas.winfo_height(), 180)
        canvas.delete("all")

        left = 44
        right = width - 28
        top = 42
        base = height - 56
        ruler_width = right - left
        denominator = self.current_denominator
        fractional_part = self.current_inches % 1
        marker_x = left + fractional_part * ruler_width

        canvas.create_rectangle(0, 0, width, height, fill="#fbfcfd", width=0)
        canvas.create_line(left, base, right, base, fill=COLORS["ink"], width=2)

        label_step = max(1, denominator // 8)
        for tick in range(denominator + 1):
            x = left + (tick / denominator) * ruler_width
            length = 18
            line_width = 1

            if tick in (0, denominator):
                length = 62
                line_width = 2
            elif tick % (denominator // 2) == 0:
                length = 54
                line_width = 2
            elif tick % (denominator // 4) == 0:
                length = 44
                line_width = 2
            elif tick % label_step == 0:
                length = 34

            color = COLORS["ink"] if tick % label_step == 0 else "#9aa7b2"
            canvas.create_line(x, base, x, base - length, fill=color, width=line_width)

            if tick % label_step == 0:
                label = "0" if tick == 0 else "1" if tick == denominator else simplify_fraction(0, tick, denominator).label.replace('"', "")
                canvas.create_text(x, base + 18, text=label, fill=COLORS["ink"], font=("Segoe UI", 9), anchor="n")

        canvas.create_line(marker_x, top, marker_x, base + 32, fill=COLORS["error"], width=3)
        canvas.create_polygon(marker_x, top - 3, marker_x - 8, top + 12, marker_x + 8, top + 12, fill=COLORS["error"])
        canvas.create_text(
            left,
            22,
            text=f'{self.current_fraction.label}  |  {self.current_inches:.4f}"',
            fill=COLORS["ink"],
            font=("Segoe UI", 10, "bold"),
            anchor="w",
        )


def main() -> None:
    app = FractionalVisualizer()
    app.mainloop()


if __name__ == "__main__":
    main()
