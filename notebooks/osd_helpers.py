"""Small helpers shared by the CS 416 study notebooks.

run_c(name, code)  -> write a C program to _build/, compile it with `cc`, run it, print output
gantt(timeline)    -> draw a Gantt chart from a list of (start, end, job) tuples
"""
import os
import subprocess

BUILD = "_build"


class Result(subprocess.CompletedProcess):
    """A CompletedProcess that doesn't clutter the notebook when it's a cell's last value."""
    def _ipython_display_(self):
        pass


def run_c(name, code, args=(), show_exit=False, timeout=20, quiet=False):
    """Write C code to _build/<name>.c, compile it, run it, and print its output.

    Returns the CompletedProcess (use .stdout / .returncode). quiet=True skips printing."""
    os.makedirs(BUILD, exist_ok=True)
    src, exe = f"{BUILD}/{name}.c", f"{BUILD}/{name}"
    with open(src, "w") as f:
        f.write(code)
    cc = subprocess.run(["cc", "-O0", "-pthread", "-w", src, "-o", exe],
                        capture_output=True, text=True)
    if cc.returncode:
        print(cc.stderr)
        return None
    r = subprocess.run([exe, *map(str, args)], capture_output=True, text=True, timeout=timeout)
    r = Result(r.args, r.returncode, r.stdout, r.stderr)
    if not quiet:
        print(r.stdout + r.stderr, end="")
    if show_exit:
        print(f"[exit status: {r.returncode}]")
    return r


COLORS = ["#4e79a7", "#f28e2b", "#59a14f", "#e15759", "#76b7b2",
          "#edc948", "#b07aa1", "#ff9da7", "#9c755f", "#bab0ac"]


def merge(timeline):
    """Merge adjacent slices of the same job: [(0,1,'A'),(1,2,'A')] -> [(0,2,'A')].

    Entries may also be (start, end, job, row) to place a slice on a specific row."""
    out = []
    for t in timeline:
        s, e, j = t[:3]
        row = t[3] if len(t) > 3 else None
        if out and out[-1][2] == j and out[-1][1] == s and out[-1][3] == row:
            out[-1] = (out[-1][0], e, j, row)
        else:
            out.append((s, e, j, row))
    return out


def gantt(timeline, title="", rows=None, ax=None, width=10):
    """Draw a Gantt chart.

    timeline: list of (start, end, job) tuples, or (start, end, job, row_label).
    rows: optional {job: row_label}. By default all jobs share one row ("CPU").
          Pass rows="job" to give each job its own row.
    """
    import matplotlib.pyplot as plt
    timeline = merge(timeline)
    jobs = sorted({t[2] for t in timeline if t[2] is not None}, key=str)
    color = {j: COLORS[i % len(COLORS)] for i, j in enumerate(jobs)}
    if rows == "job":
        rows = {j: str(j) for j in jobs}
    explicit = any(t[3] is not None for t in timeline)
    if explicit:
        labels = sorted({str(t[3]) for t in timeline if t[2] is not None})  # e.g. Q0 at bottom
    else:
        labels = sorted(set(rows.values()), key=str, reverse=True) if rows else ["CPU"]
    y = {lab: i for i, lab in enumerate(labels)}
    if ax is None:
        _, ax = plt.subplots(figsize=(width, 1.3 + 0.45 * len(labels)))
    for s, e, j, r in timeline:
        if j is None:
            continue
        row = y[str(r)] if explicit else (y[rows[j]] if rows else 0)
        ax.barh(row, e - s, left=s, color=color[j], edgecolor="black", height=0.6)
        if e - s >= (timeline[-1][1] / 60):
            ax.text((s + e) / 2, row, str(j), ha="center", va="center", color="white", fontsize=9)
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels)
    ax.set_xlabel("time")
    ax.set_xlim(0, max(t[1] for t in timeline))
    if title:
        ax.set_title(title)
    ax.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    return ax
