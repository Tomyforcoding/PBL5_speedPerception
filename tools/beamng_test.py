import socket
import struct
import csv
import time
import os
import matplotlib.pyplot as plt
# BeamNG OutGauge setting
UDP_IP = "127.0.0.1"
UDP_PORT = 4445
# OutGauge data format
FORMAT = "<I4sHbb7fII3f16s16s"
SIZE = struct.calcsize(FORMAT)
def get_next_filenames():
    number = 1
    while True:
        csv_filename = f"speedLog{number}.csv"
        graph_filename = f"speedGraph{number}.png"
        if not os.path.exists(csv_filename) and not os.path.exists(graph_filename):
            return csv_filename, graph_filename
        number += 1
# Get new filenames
csv_filename, graph_filename = get_next_filenames()
# Create UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))
print("Waiting for BeamNG data...")
# Wait for first valid BeamNG packet
while True:
    data, addr = sock.recvfrom(1024)
    if len(data) >= SIZE:
        print("BeamNG data received.")
        break
# 5-second countdown
print("Recording will start in 5 seconds...")
for i in range(5, 0, -1):
    print(i)
    time.sleep(1)
print("Start recording now.")
print("Press Ctrl + C to stop.")
print(f"CSV file: {csv_filename}")
print(f"Graph file: {graph_filename}")
# Data storage
times = []
speeds_kmh = []
speed_sum = 0.0
speed_count = 0
start_time = time.time()
with open(csv_filename, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["elapsed_time_s", "speed_mps", "speed_kmh"])
    try:
        while True:
            data, addr = sock.recvfrom(1024)
            if len(data) < SIZE:
                continue
            values = struct.unpack(FORMAT, data[:SIZE])
            speed_mps = values[5]
            speed_kmh = speed_mps * 3.6
            elapsed_time = time.time() - start_time
            times.append(elapsed_time)
            speeds_kmh.append(speed_kmh)
            speed_sum += speed_kmh
            speed_count += 1
            writer.writerow([
                round(elapsed_time, 3),
                round(speed_mps, 3),
                round(speed_kmh, 3)
            ])
            file.flush()
            print(f"Time: {elapsed_time:.1f}s | Speed: {speed_kmh:.1f} km/h")
    except KeyboardInterrupt:
        total_time = time.time() - start_time
        average_speed = speed_sum / speed_count if speed_count > 0 else 0
        print("\nStopped logging.")
        print(f"Total recording time: {total_time:.2f} seconds")
        print(f"Average speed: {average_speed:.2f} km/h")
        if speed_count > 0:
            plt.rcParams.update({
                "font.family": "Arial",
                "font.size": 12,
                "axes.labelsize": 13,
                "axes.titlesize": 14,
                "xtick.labelsize": 11,
                "ytick.labelsize": 11,
                "legend.fontsize": 11,
                "figure.dpi": 300
            })
            fig, ax = plt.subplots(figsize=(7.2, 4.5))
            ax.plot(
                times,
                speeds_kmh,
                linewidth=2.0,
                label="Speed"
            )
            ax.axhline(
                average_speed,
                linestyle="--",
                linewidth=1.6,
                label=f"Mean speed = {average_speed:.2f} km/h"
            )
            ax.set_xlabel("Time (s)")
            ax.set_ylabel("Speed (km/h)")
            ax.spines["top"].set_visible(False)
            ax.spines["right"].set_visible(False)
            ax.grid(True, linestyle="--", linewidth=0.6, alpha=0.35)
            ax.legend(frameon=False)
            text = (
                f"Duration: {total_time:.2f} s\n"
                f"Mean speed: {average_speed:.2f} km/h"
            )
            ax.text(
                0.02,
                0.95,
                text,
                transform=ax.transAxes,
                verticalalignment="top",
                bbox=dict(
                    boxstyle="round,pad=0.35",
                    facecolor="white",
                    edgecolor="lightgray",
                    alpha=0.9
                )
            )
            fig.tight_layout()
            fig.savefig(graph_filename, dpi=300, bbox_inches="tight")
            fig.savefig(graph_filename.replace(".png", ".pdf"), bbox_inches="tight")
            plt.show()
            print(f"CSV saved as {csv_filename}")
            print(f"Graph saved as {graph_filename}")
            print(f"PDF graph saved as {graph_filename.replace('.png', '.pdf')}")
