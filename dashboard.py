
import customtkinter as ctk
import psutil
import time
import threading

from tkinter import filedialog, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from system_monitor import get_system_info, get_processes
from network_monitor import check_connection, get_ip_address
from database import save_log, export_csv


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def start_dashboard():

    app = ctk.CTk()
    app.title("SysWatch - System and Network Monitor")
    app.geometry("1050x850")
    app.minsize(850, 600)

    cpu_history = []
    ram_history = []

    previous_network = psutil.net_io_counters()
    previous_time = time.monotonic()
    last_log_time = time.monotonic()

    connection = {"status": "Checking..."}
    running = True

    def monitor_connection():
        while running:
            connection["status"] = check_connection()
            time.sleep(5)

    threading.Thread(
        target=monitor_connection,
        daemon=True
    ).start()

    heading = ctk.CTkLabel(
        app,
        text="SysWatch",
        font=("Arial", 32, "bold")
    )
    heading.pack(pady=(15, 0))

    subtitle = ctk.CTkLabel(
        app,
        text="Real-Time System and Network Monitor",
        font=("Arial", 15),
        text_color="gray"
    )
    subtitle.pack(pady=(0, 15))

    content = ctk.CTkScrollableFrame(app)
    content.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    cards_frame = ctk.CTkFrame(content)
    cards_frame.pack(fill="x", pady=10)

    for column in range(4):
        cards_frame.grid_columnconfigure(column, weight=1)

    def create_card(title, column, color):

        frame = ctk.CTkFrame(
            cards_frame,
            corner_radius=12
        )

        frame.grid(
            row=0,
            column=column,
            padx=8,
            pady=10,
            sticky="nsew"
        )

        ctk.CTkLabel(
            frame,
            text=title,
            font=("Arial", 15)
        ).pack(pady=10)

        value = ctk.CTkLabel(
            frame,
            text="0%",
            font=("Arial", 28, "bold"),
            text_color=color
        )
        value.pack(pady=5)

        progress = ctk.CTkProgressBar(
            frame,
            progress_color=color
        )

        progress.pack(
            fill="x",
            padx=15,
            pady=15
        )

        progress.set(0)

        return value, progress

    cpu_label, cpu_bar = create_card(
        "CPU Usage", 0, "#38BDF8"
    )

    ram_label, ram_bar = create_card(
        "RAM Usage", 1, "#A78BFA"
    )

    disk_label, disk_bar = create_card(
        "Disk Usage", 2, "#FBBF24"
    )

    battery_label, battery_bar = create_card(
        "Battery", 3, "#4ADE80"
    )

    graph_frame = ctk.CTkFrame(content)
    graph_frame.pack(fill="x", pady=10)

    ctk.CTkLabel(
        graph_frame,
        text="Live System Performance",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    figure = Figure(
        figsize=(9, 2.6),
        dpi=100,
        facecolor="#242424"
    )

    axis = figure.add_subplot(111)
    axis.set_facecolor("#242424")

    axis.set_ylim(0, 100)
    axis.set_xlim(0, 59)

    axis.set_ylabel(
        "Usage (%)",
        color="white"
    )

    axis.set_xlabel(
        "Recent Samples",
        color="white"
    )

    axis.tick_params(colors="white")
    axis.grid(alpha=0.2)

    cpu_line, = axis.plot(
        [],
        [],
        color="#38BDF8",
        label="CPU"
    )

    ram_line, = axis.plot(
        [],
        [],
        color="#A78BFA",
        label="RAM"
    )

    axis.legend(
        facecolor="#242424",
        labelcolor="white"
    )

    figure.tight_layout()

    canvas = FigureCanvasTkAgg(
        figure,
        master=graph_frame
    )

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True,
        padx=10
    )

    network_frame = ctk.CTkFrame(content)
    network_frame.pack(fill="x", pady=10)

    ctk.CTkLabel(
        network_frame,
        text="Network Monitor",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    network_label = ctk.CTkLabel(
        network_frame,
        text="Collecting network information...",
        font=("Arial", 15)
    )
    network_label.pack(pady=10)

    ip_address = get_ip_address()

    ctk.CTkLabel(
        network_frame,
        text=f"IP Address: {ip_address}"
    ).pack(pady=(0, 10))

    uptime_label = ctk.CTkLabel(
        network_frame,
        text=""
    )
    uptime_label.pack(pady=5)

    process_frame = ctk.CTkFrame(content)
    process_frame.pack(fill="x", pady=10)

    ctk.CTkLabel(
        process_frame,
        text="Top 5 Processes by Memory",
        font=("Arial", 18, "bold")
    ).pack(pady=10)

    process_text = ctk.CTkTextbox(
        process_frame,
        height=150,
        font=("Consolas", 14)
    )

    process_text.pack(
        fill="x",
        padx=15,
        pady=10
    )

    alert_label = ctk.CTkLabel(
        content,
        text="System operating normally",
        text_color="#4ADE80",
        font=("Arial", 15)
    )
    alert_label.pack(pady=10)

    log_label = ctk.CTkLabel(
        content,
        text="Database logging enabled",
        text_color="gray",
        font=("Arial", 12)
    )
    log_label.pack(pady=5)

    def export_report():

        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")],
            initialfile="system_report.csv"
        )

        if filename:
            try:
                export_csv(filename)

                messagebox.showinfo(
                    "Success",
                    "Report exported successfully!"
                )

            except Exception as error:
                messagebox.showerror(
                    "Export Error",
                    str(error)
                )

    export_button = ctk.CTkButton(
        content,
        text="Export Performance Report",
        command=export_report,
        width=220,
        height=40,
        font=("Arial", 14, "bold")
    )

    export_button.pack(pady=15)

    def update_dashboard():

        nonlocal previous_network
        nonlocal previous_time
        nonlocal last_log_time

        info = get_system_info()

        cpu = info["cpu"]
        ram = info["ram"]
        disk = info["disk"]
        battery = info["battery"]

        cpu_label.configure(
            text=f"{cpu:.1f}%"
        )

        ram_label.configure(
            text=f"{ram:.1f}%"
        )

        disk_label.configure(
            text=f"{disk:.1f}%"
        )

        cpu_bar.set(cpu / 100)
        ram_bar.set(ram / 100)
        disk_bar.set(disk / 100)

        if battery is not None:

            battery_label.configure(
                text=f"{battery:.0f}%"
            )

            battery_bar.set(battery / 100)

        else:

            battery_label.configure(text="N/A")
            battery_bar.set(0)

        cpu_history.append(cpu)
        ram_history.append(ram)

        if len(cpu_history) > 60:
            cpu_history.pop(0)
            ram_history.pop(0)

        cpu_line.set_data(
            range(len(cpu_history)),
            cpu_history
        )

        ram_line.set_data(
            range(len(ram_history)),
            ram_history
        )

        canvas.draw_idle()

        current_network = psutil.net_io_counters()
        current_time = time.monotonic()

        elapsed = current_time - previous_time

        received = max(
            0,
            current_network.bytes_recv
            - previous_network.bytes_recv
        )

        sent = max(
            0,
            current_network.bytes_sent
            - previous_network.bytes_sent
        )

        download = received * 8 / (elapsed * 1000000)
        upload = sent * 8 / (elapsed * 1000000)

        previous_network = current_network
        previous_time = current_time

        network_label.configure(
            text=f"Download: {download:.2f} Mbps"
                 f"    |    Upload: {upload:.2f} Mbps"
                 f"    |    {connection['status']}"
        )

        hours = info["uptime"] // 3600
        minutes = (info["uptime"] % 3600) // 60

        uptime_label.configure(
            text=f"System Uptime: {hours}h {minutes}m"
        )

        process_text.configure(state="normal")
        process_text.delete("1.0", "end")

        process_text.insert(
            "end",
            f"{'PID':<10}{'Process':<30}{'Memory':>12}\n"
        )

        for pid, name, memory in get_processes():

            process_text.insert(
                "end",
                f"{pid:<10}{name[:28]:<30}"
                f"{memory:>9.1f} MiB\n"
            )

        process_text.configure(state="disabled")

        alerts = []

        if cpu > 85:
            alerts.append("High CPU usage")

        if ram > 85:
            alerts.append("High RAM usage")

        if disk > 90:
            alerts.append("Low disk space")

        if alerts:

            alert_label.configure(
                text="Warning: " + ", ".join(alerts),
                text_color="#F87171"
            )

        else:

            alert_label.configure(
                text="System operating normally",
                text_color="#4ADE80"
            )

        if current_time - last_log_time >= 5:

            try:
                save_log(
                    cpu,
                    ram,
                    disk,
                    round(download, 2),
                    round(upload, 2)
                )

                log_label.configure(
                    text="Last saved: "
                         + time.strftime("%H:%M:%S"),
                    text_color="#4ADE80"
                )

            except Exception as error:

                log_label.configure(
                    text=f"Database error: {error}",
                    text_color="#F87171"
                )

            last_log_time = current_time

        app.after(1000, update_dashboard)

    def close_app():

        nonlocal running

        running = False
        app.destroy()

    app.protocol(
        "WM_DELETE_WINDOW",
        close_app
    )

    psutil.cpu_percent(interval=None)

    app.after(1000, update_dashboard)

    app.mainloop()
