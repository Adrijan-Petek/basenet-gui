from __future__ import annotations
import json
import math
import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from basenet.generator import generate_erdos_renyi


class App(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("BaseNet GUI — Random Network Generator")
        self.geometry("980x620")
        self.minsize(900, 560)

        self.nodes_var = tk.IntVar(value=20)
        self.p_var = tk.DoubleVar(value=0.15)
        self.directed_var = tk.BooleanVar(value=False)
        self.weighted_var = tk.BooleanVar(value=False)
        self.seed_var = tk.StringVar(value="")

        self.status_var = tk.StringVar(value="Ready.")
        self._net = None
        self._layout = {}

        self._build_ui()

    def _build_ui(self) -> None:
        root = ttk.Frame(self, padding=12)
        root.pack(fill="both", expand=True)

        left = ttk.Frame(root)
        left.pack(side="left", fill="y")

        right = ttk.Frame(root)
        right.pack(side="right", fill="both", expand=True)

        # Controls
        ttk.Label(left, text="Generator", font=("Arial", 12, "bold")).pack(anchor="w", pady=(0, 8))

        form = ttk.Frame(left)
        form.pack(fill="x", pady=(0, 10))

        ttk.Label(form, text="Nodes").grid(row=0, column=0, sticky="w")
        nodes = ttk.Spinbox(form, from_=1, to=500, textvariable=self.nodes_var, width=8)
        nodes.grid(row=0, column=1, sticky="w", padx=(8, 0))

        ttk.Label(form, text="Edge p").grid(row=1, column=0, sticky="w", pady=(8, 0))
        p = ttk.Spinbox(form, from_=0.0, to=1.0, increment=0.01, format="%.2f", textvariable=self.p_var, width=8)
        p.grid(row=1, column=1, sticky="w", padx=(8, 0), pady=(8, 0))

        ttk.Checkbutton(form, text="Directed", variable=self.directed_var).grid(row=2, column=0, columnspan=2, sticky="w", pady=(10, 0))
        ttk.Checkbutton(form, text="Weighted", variable=self.weighted_var).grid(row=3, column=0, columnspan=2, sticky="w", pady=(4, 0))

        ttk.Label(form, text="Seed (optional)").grid(row=4, column=0, sticky="w", pady=(10, 0))
        ttk.Entry(form, textvariable=self.seed_var, width=12).grid(row=4, column=1, sticky="w", padx=(8, 0), pady=(10, 0))

        btns = ttk.Frame(left)
        btns.pack(fill="x", pady=(0, 12))

        ttk.Button(btns, text="Generate", command=self.on_generate).pack(fill="x")
        ttk.Button(btns, text="Export JSON…", command=self.on_export).pack(fill="x", pady=(6, 0))
        ttk.Button(btns, text="Copy JSON", command=self.on_copy).pack(fill="x", pady=(6, 0))

        ttk.Separator(left).pack(fill="x", pady=10)

        ttk.Label(left, text="Stats", font=("Arial", 12, "bold")).pack(anchor="w", pady=(0, 6))
        self.stats = tk.Text(left, width=30, height=14, wrap="word")
        self.stats.configure(state="disabled")
        self.stats.pack(fill="both", expand=False)

        # Canvas
        toolbar = ttk.Frame(right)
        toolbar.pack(fill="x", pady=(0, 8))
        ttk.Label(toolbar, text="Preview", font=("Arial", 12, "bold")).pack(side="left")
        ttk.Button(toolbar, text="Re-layout", command=self.on_layout).pack(side="right")

        self.canvas = tk.Canvas(right, background="#0f172a", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        status = ttk.Label(self, textvariable=self.status_var, anchor="w")
        status.pack(fill="x", padx=12, pady=(0, 10))

    def _parse_seed(self):
        s = self.seed_var.get().strip()
        if not s:
            return None
        try:
            return int(s)
        except ValueError:
            raise ValueError("Seed must be an integer (or empty).")

    def on_generate(self) -> None:
        try:
            seed = self._parse_seed()
            n = int(self.nodes_var.get())
            p = float(self.p_var.get())
            directed = bool(self.directed_var.get())
            weighted = bool(self.weighted_var.get())
            self._net = generate_erdos_renyi(n=n, p=p, directed=directed, weighted=weighted, seed=seed)
            self.status_var.set(f"Generated: nodes={n}, edges={len(self._net.edges)}, directed={directed}, weighted={weighted}")
            self.on_layout()
            self._update_stats()
        except Exception as e:
            messagebox.showerror("Generate failed", str(e))
            self.status_var.set("Error.")

    def on_layout(self) -> None:
        if not self._net:
            return
        self._layout = self._circular_layout(len(self._net.nodes))
        self._draw()

    def _circular_layout(self, n: int):
        # Simple deterministic layout for consistent previews
        w = max(1, self.canvas.winfo_width())
        h = max(1, self.canvas.winfo_height())
        cx, cy = w / 2, h / 2
        r = min(w, h) * 0.35
        coords = {}
        for i in range(n):
            ang = (2 * math.pi * i) / max(1, n)
            x = cx + r * math.cos(ang)
            y = cy + r * math.sin(ang)
            coords[i] = (x, y)
        return coords

    def _draw(self) -> None:
        self.canvas.delete("all")
        if not self._net:
            return

        # Edges
        for e in self._net.edges:
            x1, y1 = self._layout[e.src]
            x2, y2 = self._layout[e.dst]
            self.canvas.create_line(x1, y1, x2, y2, fill="#94a3b8", width=1)

            if self._net.directed:
                # small arrow hint (not full arrows for performance)
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                self.canvas.create_oval(mx-1, my-1, mx+1, my+1, fill="#e2e8f0", outline="")

        # Nodes
        for n in self._net.nodes:
            x, y = self._layout[n.id]
            r = 10
            self.canvas.create_oval(x-r, y-r, x+r, y+r, fill="#f8fafc", outline="#e2e8f0", width=1)
            self.canvas.create_text(x, y, text=str(n.id), fill="#0f172a", font=("Arial", 9, "bold"))

    def _update_stats(self) -> None:
        if not self._net:
            return
        n = len(self._net.nodes)
        m = len(self._net.edges)
        density = 0.0
        if self._net.directed:
            possible = n * (n - 1)
        else:
            possible = n * (n - 1) / 2
        if possible > 0:
            density = m / possible

        txt = (
            f"Nodes: {n}\n"
            f"Edges: {m}\n"
            f"Directed: {self._net.directed}\n"
            f"Weighted: {any(e.weight is not None for e in self._net.edges)}\n"
            f"Density: {density:.3f}\n"
        )
        self.stats.configure(state="normal")
        self.stats.delete("1.0", "end")
        self.stats.insert("1.0", txt)
        self.stats.configure(state="disabled")

    def _json_payload(self) -> str:
        if not self._net:
            return ""
        return json.dumps(self._net.to_dict(), indent=2)

    def on_copy(self) -> None:
        payload = self._json_payload()
        if not payload:
            messagebox.showinfo("Nothing to copy", "Generate a network first.")
            return
        self.clipboard_clear()
        self.clipboard_append(payload)
        self.status_var.set("JSON copied to clipboard.")

    def on_export(self) -> None:
        payload = self._json_payload()
        if not payload:
            messagebox.showinfo("Nothing to export", "Generate a network first.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON", "*.json"), ("All files", "*.*")],
            title="Export network as JSON",
        )
        if not path:
            return
        with open(path, "w", encoding="utf-8") as f:
            f.write(payload + "\n")
        self.status_var.set(f"Exported JSON to {os.path.basename(path)}")

def main() -> None:
    app = App()
    app.mainloop()

if __name__ == "__main__":
    main()
