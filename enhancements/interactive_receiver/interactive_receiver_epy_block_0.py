from gnuradio import gr
import pmt
import time
import math
import csv
import os
import threading

from datetime import datetime


class blk(gr.basic_block):

    def __init__(self, equalizer=1, report_interval=5.0):

        gr.basic_block.__init__(
            self,
            name="MAC Frame Counter",
            in_sig=None,
            out_sig=None
        )

        # Equalizer identification
        self.equalizer_map = {
            0: "LS",
            1: "LMS",
            2: "COMB",
            3: "STA"
        }

        self._equalizer = int(equalizer)

        self.equalizer_name = self.equalizer_map.get(
            self._equalizer, "Unknown"
        )

        self.report_interval = report_interval

        # Thread protection
        self.lock = threading.RLock()

        self.running = False

        self.csv_file = None
        self.csv_writer = None
        self.csv_path = None

        # Encoding information
        self.encoding_map = {
            0: ("BPSK", "1/2", 6),
            1: ("BPSK", "3/4", 9),
            2: ("QPSK", "1/2", 12),
            3: ("QPSK", "3/4", 18),
            4: ("16-QAM", "1/2", 24),
            5: ("16-QAM", "3/4", 36),
            6: ("64-QAM", "2/3", 48),
            7: ("64-QAM", "3/4", 54)
        }

        # MAC frame types
        self.frame_type_map = {
            0: "Management",
            1: "Control",
            2: "Data",
            3: "Extension"
        }

        # MAC frame subtypes
        self.frame_subtype_map = {
            0: {
                0: "Association Request",
                1: "Association Response",
                2: "Reassociation Request",
                3: "Reassociation Response",
                4: "Probe Request",
                5: "Probe Response",
                8: "Beacon",
                9: "ATIM",
                10: "Disassociation",
                11: "Authentication",
                12: "Deauthentication",
                13: "Action"
            },
            1: {
                7: "Control Wrapper",
                8: "Block ACK Request",
                9: "Block ACK",
                10: "PS-Poll",
                11: "RTS",
                12: "CTS",
                13: "ACK",
                14: "CF-End",
                15: "CF-End + CF-ACK"
            },
            2: {
                0: "Data",
                4: "Null",
                8: "QoS Data",
                12: "QoS Null"
            }
        }

        self.message_port_register_in(
            pmt.intern("frame")
        )

        self.set_msg_handler(
            pmt.intern("frame"),
            self.handle_frame
        )

    def reset_statistics(self):

        self.count = 0

        self.start_time = time.monotonic()
        self.last_report = self.start_time

        self.snr_sum = 0.0
        self.snr_count = 0

        self.cfo_sum = 0.0
        self.cfo_abs_sum = 0.0
        self.cfo_count = 0

        self.modulation_counts = {
            "BPSK": 0,
            "QPSK": 0,
            "16-QAM": 0,
            "64-QAM": 0,
            "Unknown": 0
        }

        self.frame_type_counts = {
            "Management": 0,
            "Control": 0,
            "Data": 0,
            "Extension": 0,
            "Unknown": 0
        }

        self.frame_subtype_counts = {}

    def open_csv(self):

        results_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "results"
        )

        os.makedirs(results_dir, exist_ok=True)

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        filename = (
            f"receiver_{self.equalizer_name}_{timestamp}.csv"
        )

        self.csv_path = os.path.join(
            results_dir,
            filename
        )

        self.csv_file = open(
            self.csv_path,
            "w",
            newline="",
            encoding="utf-8"
        )

        self.csv_writer = csv.writer(self.csv_file)

        self.csv_writer.writerow([
            "frame_number",
            "elapsed_time_s",
            "equalizer",
            "snr_db",
            "cfo_hz",
            "abs_cfo_hz",
            "encoding",
            "modulation",
            "coding_rate",
            "data_rate_mbps",
            "frame_type",
            "frame_subtype",
            "frame_length_bytes"
        ])

        self.csv_file.flush()

        print(
            "\nReceiver statistics started",
            flush=True
        )

        print(
            f"Equalizer: {self.equalizer_name}",
            flush=True
        )

        print(
            f"CSV file: {self.csv_path}",
            flush=True
        )

    def close_csv(self):

        if self.csv_file is not None:

            self.csv_file.flush()
            self.csv_file.close()

            self.csv_file = None
            self.csv_writer = None

            print(
                f"Results saved to: {self.csv_path}",
                flush=True
            )

    def start(self):

        with self.lock:

            self.close_csv()
            self.reset_statistics()
            self.open_csv()

            self.running = True

        return True

    # Dynamic equalizer property
    @property
    def equalizer(self):

        return self._equalizer

    @equalizer.setter
    def equalizer(self, value):

        self.set_equalizer(value)

    # Dynamic equalizer selection
    def set_equalizer(self, equalizer):

        new_equalizer = int(equalizer)

        if new_equalizer not in self.equalizer_map:
            return

        with self.lock:

            if new_equalizer == self._equalizer:
                return

            previous_name = self.equalizer_name

            # Save previous experiment
            if self.running:

                self.print_summary(
                    "FINAL STATISTICS BEFORE SWITCH"
                )

                self.close_csv()

            # Update equalizer
            self._equalizer = new_equalizer

            self.equalizer_name = self.equalizer_map[
                new_equalizer
            ]

            print(
                "\n================================",
                flush=True
            )

            print(
                f"Equalizer changed: "
                f"{previous_name} -> "
                f"{self.equalizer_name}",
                flush=True
            )

            print(
                "================================",
                flush=True
            )

            # Start new experiment
            if self.running:

                self.reset_statistics()
                self.open_csv()

    def get_number(self, metadata, key):

        if not pmt.is_dict(metadata):
            return None

        value = pmt.dict_ref(
            metadata,
            pmt.intern(key),
            pmt.PMT_NIL
        )

        if pmt.is_uint64(value):
            result = pmt.to_uint64(value)

        elif pmt.is_integer(value):
            result = pmt.to_long(value)

        elif pmt.is_real(value):
            result = pmt.to_double(value)

        else:
            return None

        if not math.isfinite(result):
            return None

        return result

    def handle_frame(self, msg):

        with self.lock:

            if not self.running:
                return

            if self.csv_writer is None:
                return

            self.process_frame(msg)

    def process_frame(self, msg):

        if not pmt.is_pair(msg):
            return

        metadata = pmt.car(msg)
        payload = pmt.cdr(msg)

        # Validate PDU payload
        if not pmt.is_u8vector(payload):
            return

        frame = bytes(
            pmt.u8vector_elements(payload)
        )

        if len(frame) < 2:
            return

        self.count += 1

        now = time.monotonic()

        elapsed_time = now - self.start_time

        # Extract metadata
        snr = self.get_number(metadata, "snr")

        cfo = self.get_number(
            metadata,
            "frequency offset"
        )

        encoding = self.get_number(
            metadata,
            "encoding"
        )

        # SNR statistics
        if snr is not None:

            self.snr_sum += snr
            self.snr_count += 1

        # CFO statistics
        if cfo is not None:

            self.cfo_sum += cfo
            self.cfo_abs_sum += abs(cfo)
            self.cfo_count += 1

        # Identify modulation
        modulation = "Unknown"
        coding_rate = "N/A"
        data_rate = None

        if encoding in self.encoding_map:

            modulation, coding_rate, data_rate = (
                self.encoding_map[encoding]
            )

        self.modulation_counts[modulation] += 1

        # Decode MAC Frame Control
        protocol_version = frame[0] & 0x03

        frame_type = (frame[0] >> 2) & 0x03

        frame_subtype = (frame[0] >> 4) & 0x0F

        frame_type_name = "Unknown"
        frame_subtype_name = "Unknown"

        if protocol_version == 0:

            frame_type_name = self.frame_type_map.get(
                frame_type,
                "Unknown"
            )

            frame_subtype_name = (
                self.frame_subtype_map
                .get(frame_type, {})
                .get(
                    frame_subtype,
                    f"Subtype {frame_subtype}"
                )
            )

        # Update MAC frame counters
        self.frame_type_counts[frame_type_name] += 1

        subtype_key = (
            f"{frame_type_name}: {frame_subtype_name}"
        )

        self.frame_subtype_counts[subtype_key] = (
            self.frame_subtype_counts.get(
                subtype_key,
                0
            ) + 1
        )

        # Save individual frame to CSV
        self.csv_writer.writerow([
            self.count,
            round(elapsed_time, 6),
            self.equalizer_name,
            snr,
            cfo,
            abs(cfo) if cfo is not None else None,
            encoding,
            modulation,
            coding_rate,
            data_rate,
            frame_type_name,
            frame_subtype_name,
            len(frame)
        ])

        # Periodic terminal report
        if (
            self.count == 1
            or now - self.last_report
            >= self.report_interval
        ):

            self.print_summary(
                "Receiver statistics"
            )

            self.csv_file.flush()

            self.last_report = now

    def print_summary(self, title):

        elapsed_time = (
            time.monotonic() - self.start_time
        )

        frames_per_second = (
            self.count / max(elapsed_time, 1e-9)
        )

        mean_snr = (
            f"{self.snr_sum / self.snr_count:.2f}"
            if self.snr_count else "N/A"
        )

        mean_cfo = (
            f"{self.cfo_sum / self.cfo_count:.2f}"
            if self.cfo_count else "N/A"
        )

        mean_abs_cfo = (
            f"{self.cfo_abs_sum / self.cfo_count:.2f}"
            if self.cfo_count else "N/A"
        )

        print(
            f"\n===== {title} =====\n"

            f"Equalizer: {self.equalizer_name}\n"
            f"Valid MAC frames: {self.count}\n"
            f"Execution time: {elapsed_time:.2f} s\n"
            f"Frames/s: {frames_per_second:.2f}\n"

            f"Mean SNR: {mean_snr} dB\n"
            f"Mean CFO: {mean_cfo} Hz\n"
            f"Mean Abs CFO: {mean_abs_cfo} Hz\n"

            f"SNR samples: {self.snr_count}\n"
            f"CFO samples: {self.cfo_count}\n"

            f"Modulation Counts: "
            f"{self.modulation_counts}\n"

            f"Frame Type Counts: "
            f"{self.frame_type_counts}\n"

            f"Frame Subtype Counts: "
            f"{self.frame_subtype_counts}\n",

            flush=True
        )

    def stop(self):

        with self.lock:

            self.running = False

            if self.csv_file is not None:

                self.print_summary(
                    "FINAL RECEIVER STATISTICS"
                )

                self.close_csv()

        return True