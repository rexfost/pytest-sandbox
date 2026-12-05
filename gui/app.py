"""Tk front end for the helpers in src/sandbox."""

from __future__ import annotations

import tkinter as tk
from datetime import datetime
from tkinter import filedialog, messagebox, ttk

from sandbox.calc import add, divide, mean
from sandbox.inventory import Inventory, OutOfStock
from sandbox.settings import api_url, debug_enabled
from sandbox.text import slugify, truncate, word_count

VERSION = "0.1.0"


def _fmt(value: float) -> str:
    if value == int(value):
        return str(int(value))
    return f"{value:.6g}"


def _number(text: str) -> float:
    return float(text.strip().replace(",", "."))


class CalcTab(ttk.Frame):
    def __init__(self, master: tk.Misc) -> None:
        super().__init__(master, padding=12)
        self.columnconfigure(1, weight=1)

        self.a = tk.StringVar(value="12")
        self.b = tk.StringVar(value="4")
        self.values = tk.StringVar(value="2, 4, 9")
        self.result = tk.StringVar(value="")

        ttk.Label(self, text="a").grid(row=0, column=0, sticky="w", pady=2)
        ttk.Entry(self, textvariable=self.a, width=20).grid(row=0, column=1, sticky="ew", pady=2)

        ttk.Label(self, text="b").grid(row=1, column=0, sticky="w", pady=2)
        ttk.Entry(self, textvariable=self.b, width=20).grid(row=1, column=1, sticky="ew", pady=2)

        row = ttk.Frame(self)
        row.grid(row=2, column=0, columnspan=2, sticky="w", pady=(8, 2))
        ttk.Button(row, text="Add", command=self.on_add).pack(side="left")
        ttk.Button(row, text="Divide", command=self.on_divide).pack(side="left", padx=6)

        ttk.Label(self, text="list").grid(row=3, column=0, sticky="w", pady=(14, 2))
        ttk.Entry(self, textvariable=self.values).grid(row=3, column=1, sticky="ew", pady=(14, 2))
        ttk.Button(self, text="Mean", command=self.on_mean).grid(row=4, column=0, sticky="w")

        ttk.Separator(self).grid(row=5, column=0, columnspan=2, sticky="ew", pady=14)

        ttk.Label(self, text="result").grid(row=6, column=0, sticky="w")
        ttk.Label(self, textvariable=self.result, font=("Segoe UI", 14)).grid(
            row=6, column=1, sticky="w"
        )

    def on_add(self) -> None:
        try:
            value = add(_number(self.a.get()), _number(self.b.get()))
        except ValueError:
            self.result.set("not a number")
        else:
            self.result.set(_fmt(value))

    def on_divide(self) -> None:
        try:
            value = divide(_number(self.a.get()), _number(self.b.get()))
        except ValueError:
            self.result.set("not a number")
        except ZeroDivisionError:
            self.result.set("cannot divide by zero")
        else:
            self.result.set(_fmt(value))

    def on_mean(self) -> None:
        try:
            parts = [_number(p) for p in self.values.get().split(",") if p.strip()]
            value = mean(parts)
        except ValueError:
            self.result.set("not a number")
        else:
            self.result.set(_fmt(value))


class TextTab(ttk.Frame):
    def __init__(self, master: tk.Misc) -> None:
        super().__init__(master, padding=12)
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)
        self.rowconfigure(4, weight=1)

        self.limit = tk.IntVar(value=40)

        ttk.Label(self, text="input").grid(row=0, column=0, sticky="w")
        self.input = tk.Text(self, height=6, wrap="word", undo=True)
        self.input.grid(row=1, column=0, sticky="nsew", pady=(2, 8))
        self.input.insert("1.0", "Pytest: fixtures & more!")

        row = ttk.Frame(self)
        row.grid(row=2, column=0, sticky="ew")
        ttk.Button(row, text="Slugify", command=self.on_slugify).pack(side="left")
        ttk.Button(row, text="Word count", command=self.on_count).pack(side="left", padx=6)
        ttk.Button(row, text="Truncate", command=self.on_truncate).pack(side="left")
        ttk.Spinbox(row, from_=0, to=200, width=5, textvariable=self.limit).pack(
            side="left", padx=(6, 0)
        )

        ttk.Label(self, text="output").grid(row=3, column=0, sticky="w", pady=(10, 0))
        self.output = tk.Text(self, height=6, wrap="word", state="disabled")
        self.output.grid(row=4, column=0, sticky="nsew", pady=(2, 0))

    def _text(self) -> str:
        return self.input.get("1.0", "end").rstrip("\n")

    def _show(self, value: str) -> None:
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", value)
        self.output.configure(state="disabled")

    def on_slugify(self) -> None:
        self._show(slugify(self._text()))

    def on_count(self) -> None:
        self._show(str(word_count(self._text())))

    def on_truncate(self) -> None:
        try:
            limit = int(self.limit.get())
        except (tk.TclError, ValueError):
            self._show("limit must be a number")
            return
        try:
            self._show(truncate(self._text(), limit))
        except ValueError as exc:
            self._show(str(exc))


class InventoryTab(ttk.Frame):
    def __init__(self, master: tk.Misc) -> None:
        super().__init__(master, padding=12)
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        self.inv = Inventory({"bolt": 4, "nut": 10})
        self.sku = tk.StringVar()
        self.qty = tk.IntVar(value=1)
        self.total = tk.StringVar()

        self.tree = ttk.Treeview(self, columns=("sku", "qty"), show="headings", height=9)
        self.tree.heading("sku", text="sku")
        self.tree.heading("qty", text="qty")
        self.tree.column("sku", width=220)
        self.tree.column("qty", width=80, anchor="e")
        self.tree.grid(row=1, column=0, sticky="nsew")

        bar = ttk.Frame(self)
        bar.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        ttk.Label(bar, text="sku").pack(side="left")
        ttk.Entry(bar, textvariable=self.sku, width=16).pack(side="left", padx=(4, 10))
        ttk.Label(bar, text="qty").pack(side="left")
        ttk.Spinbox(bar, from_=1, to=999, width=5, textvariable=self.qty).pack(
            side="left", padx=(4, 10)
        )
        ttk.Button(bar, text="Add", command=self.on_add).pack(side="left")
        ttk.Button(bar, text="Remove", command=self.on_remove).pack(side="left", padx=6)

        bottom = ttk.Frame(self)
        bottom.grid(row=2, column=0, sticky="ew", pady=(8, 0))
        ttk.Button(bottom, text="Save...", command=self.on_save).pack(side="left")
        ttk.Button(bottom, text="Load...", command=self.on_load).pack(side="left", padx=6)
        ttk.Label(bottom, textvariable=self.total).pack(side="right")

        self.refresh()

    def refresh(self) -> None:
        for row in self.tree.get_children():
            self.tree.delete(row)
        for name, count in sorted(self.inv.items()):
            self.tree.insert("", "end", values=(name, count))
        self.total.set(f"total: {self.inv.total()}   skus: {len(self.inv)}")

    def _qty(self) -> int:
        try:
            return int(self.qty.get())
        except (tk.TclError, ValueError):
            return 0

    def on_add(self) -> None:
        name = self.sku.get().strip()
        if not name:
            messagebox.showinfo("inventory", "sku cannot be empty")
            return
        try:
            self.inv.add(name, self._qty())
        except ValueError as exc:
            messagebox.showerror("inventory", str(exc))
            return
        self.sku.set("")
        self.refresh()

    def on_remove(self) -> None:
        name = self.sku.get().strip()
        if not name:
            messagebox.showinfo("inventory", "pick a sku first")
            return
        try:
            self.inv.remove(name, self._qty())
        except KeyError:
            messagebox.showerror("inventory", f"{name} is not in stock")
            return
        except (OutOfStock, ValueError) as exc:
            messagebox.showerror("inventory", str(exc))
            return
        self.sku.set("")
        self.refresh()

    def on_save(self) -> None:
        path = filedialog.asksaveasfilename(
            defaultextension=".json", filetypes=[("json", "*.json")]
        )
        if path:
            self.inv.save(path)
            self.total.set(f"saved to {path}")

    def on_load(self) -> None:
        path = filedialog.askopenfilename(filetypes=[("json", "*.json")])
        if not path:
            return
        try:
            self.inv = Inventory.load(path)
        except (OSError, ValueError) as exc:
            messagebox.showerror("inventory", f"could not load:\n{exc}")
            return
        self.refresh()


class ChecksTab(ttk.Frame):
    def __init__(self, master: tk.Misc) -> None:
        super().__init__(master, padding=12)
        self.columnconfigure(0, weight=1)
        self.rowconfigure(2, weight=1)

        self.summary = tk.StringVar(value="not run yet")

        head = ttk.Frame(self)
        head.grid(row=0, column=0, sticky="ew")
        ttk.Button(head, text="Run checks", command=self.run_checks).pack(side="left")
        ttk.Label(head, textvariable=self.summary).pack(side="right")

        ttk.Label(self, text="same checks as tests/, minus pytest").grid(
            row=1, column=0, sticky="w", pady=(8, 4)
        )

        self.output = tk.Text(self, height=14, wrap="none", state="disabled")
        self.output.grid(row=2, column=0, sticky="nsew")

    def run_checks(self) -> None:
        started = datetime.now()
        passed = 0
        failed = 0

        self.output.configure(state="normal")
        self.output.delete("1.0", "end")

        for name, fn in CHECKS:
            try:
                fn()
            except Exception as exc:
                failed += 1
                self.output.insert("end", f"FAIL  {name}\n      {type(exc).__name__}: {exc}\n")
            else:
                passed += 1
                self.output.insert("end", f"ok    {name}\n")

        elapsed = (datetime.now() - started).total_seconds()
        self.output.configure(state="disabled")
        self.summary.set(f"{passed} passed, {failed} failed in {elapsed:.3f}s")


class AboutTab(ttk.Frame):
    def __init__(self, master: tk.Misc) -> None:
        super().__init__(master, padding=12)
        self.columnconfigure(1, weight=1)

        self.url = tk.StringVar(value=api_url())
        self.debug = tk.StringVar(value="yes" if debug_enabled() else "no")

        ttk.Label(self, text="version").grid(row=0, column=0, sticky="w", pady=3)
        ttk.Label(self, text=VERSION).grid(row=0, column=1, sticky="w", pady=3)

        ttk.Label(self, text="api").grid(row=1, column=0, sticky="w", pady=3)
        ttk.Label(self, textvariable=self.url).grid(row=1, column=1, sticky="w", pady=3)

        ttk.Label(self, text="debug").grid(row=2, column=0, sticky="w", pady=3)
        ttk.Label(self, textvariable=self.debug).grid(row=2, column=1, sticky="w", pady=3)

        ttk.Button(self, text="Re-read env", command=self.reload).grid(
            row=3, column=0, sticky="w", pady=(12, 0)
        )

        ttk.Label(
            self,
            text="SANDBOX_API_URL and SANDBOX_DEBUG are read at startup.",
            foreground="#555",
        ).grid(row=4, column=0, columnspan=2, sticky="w", pady=(12, 0))

    def reload(self) -> None:
        self.url.set(api_url())
        self.debug.set("yes" if debug_enabled() else "no")


def _expect_raises(kind: type[BaseException], fn) -> None:
    try:
        fn()
    except kind:
        return
    raise AssertionError(f"{kind.__name__} not raised")


def _add_works() -> None:
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def _add_floats() -> None:
    assert abs(add(0.1, 0.2) - 0.3) < 1e-12


def _divide_works() -> None:
    assert divide(7, 2) == 3.5


def _divide_guard() -> None:
    _expect_raises(ZeroDivisionError, lambda: divide(1, 0))


def _mean_works() -> None:
    assert mean([2, 4, 9]) == 5


def _mean_empty() -> None:
    _expect_raises(ValueError, lambda: mean([]))


def _slugify_works() -> None:
    assert slugify("Pytest: fixtures & more!") == "pytest-fixtures-more"


def _word_count_works() -> None:
    assert word_count("one two three") == 3


def _truncate_works() -> None:
    assert truncate("abcdefghij", 6) == "abc..."


def _truncate_guard() -> None:
    _expect_raises(ValueError, lambda: truncate("abc", -1))


def _inventory_add() -> None:
    inv = Inventory({"bolt": 4})
    inv.add("nut", 2)
    assert inv.quantity("nut") == 2
    assert inv.total() == 6


def _inventory_out_of_stock() -> None:
    inv = Inventory({"bolt": 4})
    _expect_raises(OutOfStock, lambda: inv.remove("bolt", 5))


CHECKS = [
    ("calc.add", _add_works),
    ("calc.add floats", _add_floats),
    ("calc.divide", _divide_works),
    ("calc.divide by zero", _divide_guard),
    ("calc.mean", _mean_works),
    ("calc.mean empty", _mean_empty),
    ("text.slugify", _slugify_works),
    ("text.word_count", _word_count_works),
    ("text.truncate", _truncate_works),
    ("text.truncate negative", _truncate_guard),
    ("inventory.add", _inventory_add),
    ("inventory.out_of_stock", _inventory_out_of_stock),
]


def main() -> None:
    root = tk.Tk()
    root.title(f"sandbox toolbox {VERSION}")
    root.geometry("780x540")
    root.minsize(660, 470)

    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True, padx=8, pady=8)
    notebook.add(CalcTab(notebook), text="Calc")
    notebook.add(TextTab(notebook), text="Text")
    notebook.add(InventoryTab(notebook), text="Inventory")
    notebook.add(ChecksTab(notebook), text="Checks")
    notebook.add(AboutTab(notebook), text="About")

    root.mainloop()


if __name__ == "__main__":
    main()
