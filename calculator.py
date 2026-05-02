"""
Custom calculator UI (customtkinter).

Stub functions below return None until you implement them.
Install: pip install customtkinter
Run: python calculator.py
"""

from __future__ import annotations

import customtkinter as ctk
from typing import Any, Callable, Optional
import cmath


# -----------------------------------------------------------------------------
# CONSTANTS — populate these yourself
# -----------------------------------------------------------------------------

def E(x,y):
    """EML function : exp(x) - ln(y)"""
    return cmath.exp(x) - cmath.log(y)

def constant_e() -> Optional[Any]:
    """Euler's number e."""
    return 	E(1,1)


def constant_pi() -> Optional[Any]:
    """Pi π."""
    return cmath.pi


def constant_i() -> Optional[Any]:
    """Imaginary unit i."""
    return cmath.sqrt(-1)


# -----------------------------------------------------------------------------
# SINGLE-ARGUMENT FUNCTIONS — populate these yourself
# -----------------------------------------------------------------------------


def fn_exp(x: Any) -> Optional[Any]:
    """exp(x)."""
    return E(x,1)


def fn_ln(x: Any) -> Optional[Any]:
    """Natural logarithm ln(x)."""
    return E(1,fn_exp(E(1,x)))


def fn_inv(x: Any) -> Optional[Any]:
    """Multiplicative inverse 1/x."""
    return fn_exp(fn_minus(fn_ln(x)))


def fn_minus(x: Any) -> Optional[Any]:
    """Unary minus −x."""
    return fn_ln(1) - x


def fn_half(x: Any) -> Optional[Any]:
    """x / 2."""
    return x/2


def fn_sqrt(x: Any) -> Optional[Any]:
    """Square root √x."""
    return fn_exp(fn_half(fn_ln(x)))


def fn_sqr(x: Any) -> Optional[Any]:
    """Square x²."""
    return fn_exp(fn_ln(x)*2)


def fn_sigma(x: Any) -> Optional[Any]:
    """σ(x) — define your convention (e.g. logistic sigmoid)."""
    return fn_inv(E(fn_minus(x),fn_exp(-1)))


def fn_sin(x: Any) -> Optional[Any]:
    """sin(x)."""
    return fn_cos(x - cmath.pi/2)


def fn_cos(x: Any) -> Optional[Any]:
    """cos(x)."""
    return fn_cosh((fn_sqrt(fn_minus(fn_sqr(x)))))


def fn_tan(x: Any) -> Optional[Any]:
    """tan(x)."""
    return fn_sin(x) / fn_cos(x)


def fn_arcsin(x: Any) -> Optional[Any]:
    """arcsin(x)."""
    return fn_half(constant_pi) - fn_arccos(x)


def fn_arccos(x: Any) -> Optional[Any]:
    """arccos(x)."""
    return fn_arcosh(fn_cos(fn_arcosh(x)))


def fn_arctan(x: Any) -> Optional[Any]:
    """arctan(x)."""
    return fn_arcsin(fn_tanh(fn_arsinh(x)))


def fn_sinh(x: Any) -> Optional[Any]:
    """sinh(x)."""
    return E(x, fn_exp(fn_cosh(x)))


def fn_cosh(x: Any) -> Optional[Any]:
    """cosh(x)."""
    return op_avg(fn_exp(x), fn_exp(fn_minus(x)))


def fn_tanh(x: Any) -> Optional[Any]:
    """tanh(x)."""
    return fn_sinh(x) / fn_cosh(x)


def fn_arsinh(x: Any) -> Optional[Any]:
    """Inverse hyperbolic sine arsinh(x)."""
    return fn_ln(x + op_hypot(-1, x))


def fn_arcosh(x: Any) -> Optional[Any]:
    """Inverse hyperbolic cosine arcosh(x)."""
    return fn_arsinh(op_hypot(x, fn_sqrt(-1)))


def fn_artanh(x: Any) -> Optional[Any]:
    """Inverse hyperbolic tangent artanh(x)."""
    return fn_arsinh(fn_inv(fn_tan(fn_arccos(x))))


# -----------------------------------------------------------------------------
# TWO-ARGUMENT OPERATIONS — populate these yourself
# -----------------------------------------------------------------------------


def op_add(x: Any, y: Any) -> Optional[Any]:
    """x + y."""
    return x - (fn_minus(y))


def op_sub(x: Any, y: Any) -> Optional[Any]:
    """x − y."""
    return E(fn_ln(x), fn_exp(y))


def op_mul(x: Any, y: Any) -> Optional[Any]:
    """x × y."""
    return fn_exp(fn_ln(x) + fn_ln(y))


def op_div(x: Any, y: Any) -> Optional[Any]:
    """x ÷ y."""
    return x * fn_inv(y)


def op_logx(x: Any, y: Any) -> Optional[Any]:
    """log base x of y — define argument order as you prefer."""
    return fn_ln(y) / fn_ln(x)


def op_pow(x: Any, y: Any) -> Optional[Any]:
    """pow(x, y)."""
    return fn_exp(fn_ln(x) * y)


def op_avg(x: Any, y: Any) -> Optional[Any]:
    """Average of x and y."""
    return fn_half(op_add(x, y))


def op_hypot(x: Any, y: Any) -> Optional[Any]:
    """hypot(x, y)."""
    return fn_sqrt(op_add(fn_sqr(x), fn_sqr(y)))


# -----------------------------------------------------------------------------
# Calculator logic + UI
# -----------------------------------------------------------------------------

BINARY_OPS: dict[str, Callable[[Any, Any], Optional[Any]]] = {
    "add": op_add,
    "sub": op_sub,
    "mul": op_mul,
    "div": op_div,
    "logx": op_logx,
    "pow": op_pow,
    "avg": op_avg,
    "hypot": op_hypot,
}

UNARY_FUNCS: dict[str, Callable[[Any], Optional[Any]]] = {
    "exp": fn_exp,
    "ln": fn_ln,
    "inv": fn_inv,
    "minus": fn_minus,
    "half": fn_half,
    "sqrt": fn_sqrt,
    "sqr": fn_sqr,
    "sigma": fn_sigma,
    "sin": fn_sin,
    "cos": fn_cos,
    "tan": fn_tan,
    "arcsin": fn_arcsin,
    "arccos": fn_arccos,
    "arctan": fn_arctan,
    "sinh": fn_sinh,
    "cosh": fn_cosh,
    "tanh": fn_tanh,
    "arsinh": fn_arsinh,
    "arcosh": fn_arcosh,
    "artanh": fn_artanh,
}


def parse_display_value(text: str) -> Any:
    """Parse user input into a numeric type."""
    s = text.strip()
    if not s:
        raise ValueError("Enter a number first.")
    try:
        return int(s)
    except ValueError:
        pass
    try:
        return float(s)
    except ValueError:
        pass
    try:
        return complex(s.replace(" ", ""))
    except ValueError as exc:
        raise ValueError(f"Cannot parse: {text!r}") from exc


def format_result(value: Any) -> str:
    if isinstance(value, complex):
        if value.imag == 0:
            return format_result(value.real)
        # Cleaner than default repr for common cases
        r, im = value.real, value.imag
        if im >= 0:
            return f"{r}+{im}j"
        return f"{r}{im}j"
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


class CalculatorApp(ctk.CTk):
    COLOR_CONSTANT = "#c9a227"
    COLOR_CONSTANT_HOVER = "#a88420"
    COLOR_FUNCTION = "#2563eb"
    COLOR_FUNCTION_HOVER = "#1d4ed8"
    COLOR_OPERATION = "#15803d"
    COLOR_OPERATION_HOVER = "#166534"
    COLOR_NUMBER = "#374151"
    COLOR_NUMBER_HOVER = "#4b5563"
    COLOR_CONTROL = "#6b7280"
    COLOR_CONTROL_HOVER = "#9ca3af"

    def __init__(self) -> None:
        super().__init__()
        self.title("Custom Calculator")
        self.geometry("520x780")
        self.minsize(480, 700)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        self._expression_line = ""
        self._current_input = ""
        self._stored_x: Optional[Any] = None
        self._pending_op: Optional[str] = None
        self._just_evaluated = False
        self._error_active = False

        self._build_ui()
        self._refresh_display()

    def _build_ui(self) -> None:
        self.grid_columnconfigure(0, weight=1)

        disp = ctk.CTkFrame(self, fg_color=("gray85", "#1e1e2e"), corner_radius=12)
        disp.grid(row=0, column=0, sticky="ew", padx=14, pady=(14, 8))
        disp.grid_columnconfigure(0, weight=1)

        self.lbl_expr = ctk.CTkLabel(
            disp,
            text="",
            anchor="e",
            font=ctk.CTkFont(size=14),
            text_color=("gray40", "#94a3b8"),
            height=22,
        )
        self.lbl_expr.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 2))

        self.lbl_value = ctk.CTkLabel(
            disp,
            text="0",
            anchor="e",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color=("gray10", "#f8fafc"),
            height=40,
        )
        self.lbl_value.grid(row=1, column=0, sticky="ew", padx=12, pady=(2, 12))

        body = ctk.CTkScrollableFrame(self, fg_color="transparent")
        body.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))
        self.grid_rowconfigure(1, weight=1)
        body.grid_columnconfigure(0, weight=1)

        row = 0
        row = self._section_constants(body, row)
        row = self._section_functions(body, row)
        row = self._section_operations(body, row)
        self._section_numbers(body, row)

    def _section_constants(self, parent: ctk.CTkScrollableFrame, start_row: int) -> int:
        frame = self._labeled_section(parent, start_row, "Constants")
        inner = ctk.CTkFrame(frame, fg_color="transparent")
        inner.pack(fill="x", pady=(4, 8))
        for i, (label, getter) in enumerate(
            [("e", constant_e), ("π", constant_pi), ("i", constant_i)]
        ):
            btn = self._mk_btn(inner, label, self.COLOR_CONSTANT, self.COLOR_CONSTANT_HOVER)
            btn.configure(command=lambda g=getter: self._on_constant(g))
            btn.grid(row=0, column=i, padx=4, pady=4, sticky="ew")
            inner.grid_columnconfigure(i, weight=1)
        return start_row + 1

    def _section_functions(self, parent: ctk.CTkScrollableFrame, start_row: int) -> int:
        frame = self._labeled_section(parent, start_row, "Functions")
        inner = ctk.CTkFrame(frame, fg_color="transparent")
        inner.pack(fill="x", pady=(4, 8))

        rows = [
            [("exp", "exp"), ("ln", "ln"), ("inv", "inv"), ("minus", "minus"), ("half", "half")],
            [("sqrt", "√"), ("sqr", "x²"), ("σ", "sigma"), ("sin", "sin"), ("cos", "cos")],
            [("tan", "tan"), ("arcsin", "arcsin"), ("arccos", "arccos"), ("arctan", "arctan")],
            [
                ("sinh", "sinh"),
                ("cosh", "cosh"),
                ("tanh", "tanh"),
                ("arsinh", "arsinh"),
                ("arcosh", "arcosh"),
            ],
            [("artanh", "artanh")],
        ]
        for r, row_btns in enumerate(rows):
            for c, (_disp, key) in enumerate(row_btns):
                btn = self._mk_btn(inner, _disp, self.COLOR_FUNCTION, self.COLOR_FUNCTION_HOVER)
                btn.configure(command=lambda k=key: self._on_unary(k))
                btn.grid(row=r, column=c, padx=3, pady=3, sticky="ew")
        for c in range(5):
            inner.grid_columnconfigure(c, weight=1)
        return start_row + 1

    def _section_operations(self, parent: ctk.CTkScrollableFrame, start_row: int) -> int:
        frame = self._labeled_section(parent, start_row, "Operations")
        inner = ctk.CTkFrame(frame, fg_color="transparent")
        inner.pack(fill="x", pady=(4, 8))

        ops = [
            [("x+y", "add"), ("x−y", "sub"), ("x×y", "mul"), ("x÷y", "div")],
            [("logₓ(y)", "logx"), ("pow", "pow"), ("avg", "avg"), ("hypot", "hypot")],
        ]
        for r, row_btns in enumerate(ops):
            for c, (disp, key) in enumerate(row_btns):
                btn = self._mk_btn(inner, disp, self.COLOR_OPERATION, self.COLOR_OPERATION_HOVER)
                btn.configure(command=lambda k=key: self._on_binary_press(k))
                btn.grid(row=r, column=c, padx=3, pady=3, sticky="ew")
        for c in range(4):
            inner.grid_columnconfigure(c, weight=1)
        return start_row + 1

    def _section_numbers(self, parent: ctk.CTkScrollableFrame, start_row: int) -> None:
        frame = self._labeled_section(parent, start_row, "Numbers")
        inner = ctk.CTkFrame(frame, fg_color="transparent")
        inner.pack(fill="x", pady=(4, 10))

        def cell_color(kind: str) -> tuple[str, str]:
            if kind in ("clear", "back"):
                return self.COLOR_CONTROL, self.COLOR_CONTROL_HOVER
            return self.COLOR_NUMBER, self.COLOR_NUMBER_HOVER

        # 5-column grid to match plan: top row includes C / backspace.
        specs: list[dict[str, Any]] = [
            {"row": 0, "col": 0, "symbol": "7", "kind": "digit"},
            {"row": 0, "col": 1, "symbol": "8", "kind": "digit"},
            {"row": 0, "col": 2, "symbol": "9", "kind": "digit"},
            {"row": 0, "col": 3, "symbol": "C", "kind": "clear"},
            {"row": 0, "col": 4, "symbol": "⌫", "kind": "back"},
            {"row": 1, "col": 0, "symbol": "4", "kind": "digit"},
            {"row": 1, "col": 1, "symbol": "5", "kind": "digit"},
            {"row": 1, "col": 2, "symbol": "6", "kind": "digit"},
            {"row": 2, "col": 0, "symbol": "1", "kind": "digit"},
            {"row": 2, "col": 1, "symbol": "2", "kind": "digit"},
            {"row": 2, "col": 2, "symbol": "3", "kind": "digit"},
            {"row": 3, "col": 0, "symbol": "0", "kind": "digit", "columnspan": 2},
            {"row": 3, "col": 2, "symbol": ".", "kind": "dot"},
            {"row": 3, "col": 3, "symbol": "=", "kind": "eq", "columnspan": 2},
        ]

        for spec in specs:
            r = spec["row"]
            c = spec["col"]
            symbol = spec["symbol"]
            kind = spec["kind"]
            grid_extra = {k: v for k, v in spec.items() if k not in ("row", "col", "symbol", "kind")}
            fg, hg = cell_color(kind)
            btn = self._mk_btn(inner, symbol, fg, hg)
            if kind == "digit":
                btn.configure(command=lambda ch=symbol: self._on_digit(ch))
            elif kind == "dot":
                btn.configure(command=self._on_dot)
            elif kind == "clear":
                btn.configure(command=self._on_clear)
            elif kind == "back":
                btn.configure(command=self._on_backspace)
            elif kind == "eq":
                btn.configure(command=self._on_equals)
            btn.grid(row=r, column=c, padx=3, pady=3, sticky="nsew", **grid_extra)

        for cc in range(5):
            inner.grid_columnconfigure(cc, weight=1)
        for rr in range(4):
            inner.grid_rowconfigure(rr, weight=1)

    def _labeled_section(self, parent: ctk.CTkScrollableFrame, row: int, title: str) -> ctk.CTkFrame:
        outer = ctk.CTkFrame(parent, fg_color=("gray88", "#252536"), corner_radius=10)
        outer.grid(row=row, column=0, sticky="ew", pady=(0, 10))
        outer.grid_columnconfigure(0, weight=1)
        lab = ctk.CTkLabel(
            outer,
            text=title,
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color=("gray30", "#cbd5e1"),
            anchor="w",
        )
        lab.pack(fill="x", padx=12, pady=(10, 0))
        return outer

    def _mk_btn(
        self,
        parent: ctk.CTkFrame,
        text: str,
        fg: str,
        hover: str,
        height: int = 38,
    ) -> ctk.CTkButton:
        return ctk.CTkButton(
            parent,
            text=text,
            height=height,
            corner_radius=8,
            fg_color=fg,
            hover_color=hover,
            font=ctk.CTkFont(size=13, weight="bold"),
        )

    def _refresh_display(self) -> None:
        self.lbl_expr.configure(text=self._expression_line or "")
        shown = self._current_input if self._current_input else "0"
        self.lbl_value.configure(text=shown)
        if self._error_active:
            self.lbl_value.configure(text_color="#f87171")
        else:
            self.lbl_value.configure(text_color=("gray10", "#f8fafc"))

    def _set_error(self, message: str) -> None:
        self._expression_line = ""
        self._current_input = message
        self._error_active = True
        self._stored_x = None
        self._pending_op = None
        self._just_evaluated = False
        self._refresh_display()

    def _clear_error_if_needed(self) -> None:
        if self._error_active:
            self._error_active = False
            self._current_input = ""

    def _on_digit(self, ch: str) -> None:
        self._clear_error_if_needed()
        if self._just_evaluated:
            self._current_input = ""
            self._just_evaluated = False
        self._current_input += ch
        self._refresh_display()

    def _on_dot(self) -> None:
        self._clear_error_if_needed()
        if self._just_evaluated:
            self._current_input = ""
            self._just_evaluated = False
        if "." in self._current_input:
            return
        if not self._current_input:
            self._current_input = "0"
        self._current_input += "."
        self._refresh_display()

    def _on_backspace(self) -> None:
        self._clear_error_if_needed()
        self._current_input = self._current_input[:-1]
        self._refresh_display()

    def _on_clear(self) -> None:
        self._expression_line = ""
        self._current_input = ""
        self._stored_x = None
        self._pending_op = None
        self._just_evaluated = False
        self._error_active = False
        self._refresh_display()

    def _on_constant(self, getter: Callable[[], Optional[Any]]) -> None:
        self._clear_error_if_needed()
        try:
            value = getter()
        except Exception as exc:
            name = getter.__name__
            self._set_error(f"{name}: {exc}")
            return
        if value is None:
            self._set_error(f"Implement {getter.__name__}()")
            return
        self._current_input = format_result(value)
        self._just_evaluated = True
        self._expression_line = ""
        self._refresh_display()

    def _on_unary(self, key: str) -> None:
        self._clear_error_if_needed()
        fn = UNARY_FUNCS[key]
        try:
            x = parse_display_value(self._current_input if self._current_input else "0")
        except ValueError as exc:
            self._set_error(str(exc))
            return
        try:
            result = fn(x)
        except Exception as exc:
            self._set_error(f"{fn.__name__}: {exc}")
            return
        if result is None:
            self._set_error(f"Implement {fn.__name__}")
            return
        self._expression_line = f"{fn.__name__}({format_result(x)})"
        self._current_input = format_result(result)
        self._just_evaluated = True
        self._stored_x = None
        self._pending_op = None
        self._refresh_display()

    def _binary_symbol(self, key: str) -> str:
        return {
            "add": "+",
            "sub": "−",
            "mul": "×",
            "div": "÷",
            "logx": "log",
            "pow": "^",
            "avg": "avg",
            "hypot": "hypot",
        }.get(key, key)

    def _on_binary_press(self, key: str) -> None:
        self._clear_error_if_needed()
        try:
            x = parse_display_value(self._current_input if self._current_input else "0")
        except ValueError as exc:
            self._set_error(str(exc))
            return
        self._stored_x = x
        self._pending_op = key
        sym = self._binary_symbol(key)
        self._expression_line = f"{format_result(x)} {sym}"
        self._current_input = ""
        self._just_evaluated = False
        self._refresh_display()

    def _on_equals(self) -> None:
        self._clear_error_if_needed()
        if self._pending_op is None:
            self._just_evaluated = True
            self._refresh_display()
            return
        if self._stored_x is None:
            self._set_error("Missing first operand.")
            return
        try:
            y = parse_display_value(self._current_input if self._current_input else "0")
        except ValueError as exc:
            self._set_error(str(exc))
            return
        op_fn = BINARY_OPS[self._pending_op]
        sym = self._binary_symbol(self._pending_op)
        try:
            result = op_fn(self._stored_x, y)
        except Exception as exc:
            self._set_error(f"{op_fn.__name__}: {exc}")
            return
        if result is None:
            self._set_error(f"Implement {op_fn.__name__}")
            return
        self._expression_line = f"{format_result(self._stored_x)} {sym} {format_result(y)}"
        self._current_input = format_result(result)
        self._stored_x = None
        self._pending_op = None
        self._just_evaluated = True
        self._refresh_display()


def main() -> None:
    app = CalculatorApp()
    app.mainloop()


if __name__ == "__main__":
    main()
