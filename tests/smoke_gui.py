"""Exercise the installed CPU monitor with real Tk widgets and live CPU data."""

import tkinter as tk
from importlib.metadata import version

from cpu_monitor import __version__
from cpu_monitor.ui.main_window import CPUGraphApp


def check_gui():
    assert version("cpu-monitor") == __version__
    app = CPUGraphApp(interval_ms=100, max_cores=4)

    def wait_for_tick():
        # Run Tk's event loop long enough for a scheduled reading.
        done = tk.BooleanVar(master=app)
        app.after(2 * app.interval_ms, done.set, True)
        app.wait_variable(done)

    def chart_labels():
        return {
            app.canvas.itemcget(item, "text")
            for item in app.canvas.find_all()
            if app.canvas.type(item) == "text"
        }

    try:
        wait_for_tick()
        assert app.sample_count > 0
        assert "Current:" in app.status_label["text"]
        assert "CPU Utilization (%) - Overall" in chart_labels()

        app.pause_button.invoke()
        paused_count = app.sample_count
        wait_for_tick()
        assert app.sample_count == paused_count
        assert app.pause_button["text"] == "Resume"

        app.view_button.invoke()
        assert "Core 0" in chart_labels()
        assert app.sample_count == paused_count

        buttons = app.pause_button.master.winfo_children()
        clear = next(
            b for b in buttons if isinstance(b, tk.Button) and b["text"] == "Clear"
        )
        clear.invoke()
        assert app.sample_count == 0
        assert app.status_label["text"].startswith("History cleared")
        assert all(not any(history) for history in app.per_core_data)

        app.pause_button.invoke()
        wait_for_tick()
        assert app.sample_count > 0
        assert "Current:" in app.status_label["text"]
        assert "Core 0" in chart_labels()

        app.view_button.invoke()
        assert "CPU Utilization (%) - Overall" in chart_labels()
    finally:
        app.destroy()


if __name__ == "__main__":
    check_gui()
