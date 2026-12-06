
# Experimental Custom Sync Short
# Based on gr-ieee802-11 by Bastian Bloessl
# SPDX-License-Identifier: GPL-3.0-or-later

import numpy as np
from gnuradio import gr
import pmt


class blk(gr.basic_block):

    def __init__(
        self,
        threshold=0.8,
        min_plateau=16,
        min_gap=480,
        max_samples=43200,
        dynamic_enabled=True,
        safety_margin=400
    ):

        gr.basic_block.__init__(
            self,
            name="Custom Sync Short",
            in_sig=[
                np.complex64,
                np.complex64,
                np.float32
            ],
            out_sig=[np.complex64]
        )

        self.threshold = threshold
        self.min_plateau = min_plateau
        self.min_gap = min_gap
        self.max_samples = max_samples
        self.dynamic_enabled = dynamic_enabled
        self.safety_margin = safety_margin

        self.set_tag_propagation_policy(gr.TPP_DONT)

        self.message_port_register_in(
            pmt.intern("frame_info")
        )

        self.set_msg_handler(
            pmt.intern("frame_info"),
            self.handle_frame_info
        )

        self.reset_statistics()

    def reset_statistics(self):

        self.state = "SEARCH"
        self.plateau = 0
        self.copied = 0
        self.freq_offset = 0.0

        # Dynamic frame length
        self.current_frame_limit = self.max_samples
        self.learned_length = None
        self.learned_signature = None
        self.dynamic_suspended = False

        # Sample counters
        self.input_samples = 0
        self.forwarded_samples = 0
        self.discarded_samples = 0

        # Detection counters
        self.frame_detections = 0
        self.back_to_back_detections = 0
        self.max_samples_reached = 0

        # Dynamic length counters
        self.dynamic_frames = 0
        self.dynamic_stops = 0

        # Feedback counters
        self.feedback_received = 0
        self.invalid_feedback = 0
        self.length_mismatches = 0

    def start(self):

        self.reset_statistics()

        print(
            "\n===== CUSTOM SYNC SHORT STARTED =====\n"
            f"Dynamic Enabled: {self.dynamic_enabled}\n"
            f"Safety Margin: {self.safety_margin}\n"
            f"Maximum Samples: {self.max_samples}\n"
            "Mode: Controlled homogeneous frames\n",
            flush=True
        )

        return True

    def forecast(self, noutput_items, ninputs):

        return [1] * ninputs

    # ------------------------------------------
    # Receive frame length feedback
    # ------------------------------------------

    def handle_frame_info(self, msg):

        if not pmt.is_dict(msg):

            self.invalid_feedback += 1
            return

        try:

            frame_bytes = int(
                pmt.to_python(
                    pmt.dict_ref(
                        msg,
                        pmt.intern("frame_bytes"),
                        pmt.PMT_NIL
                    )
                )
            )

            encoding = int(
                pmt.to_python(
                    pmt.dict_ref(
                        msg,
                        pmt.intern("encoding"),
                        pmt.PMT_NIL
                    )
                )
            )

            total_samples = int(
                pmt.to_python(
                    pmt.dict_ref(
                        msg,
                        pmt.intern("total_samples"),
                        pmt.PMT_NIL
                    )
                )
            )

            equalizer_offset = int(
                pmt.to_python(
                    pmt.dict_ref(
                        msg,
                        pmt.intern("equalizer_offset"),
                        pmt.PMT_NIL
                    )
                )
            )

        except (TypeError, ValueError, RuntimeError):

            self.invalid_feedback += 1
            return

        if (
            not 0 <= frame_bytes <= 4095
            or not 0 <= encoding <= 7
            or total_samples <= 0
        ):

            self.invalid_feedback += 1
            return

        self.feedback_received += 1

        # Validate nominal PPDU length
        n_dbps = [
            24, 36, 48, 72,
            96, 144, 192, 216
        ][encoding]

        n_symbols = (
            16 + 8 * frame_bytes + 6
            + n_dbps - 1
        ) // n_dbps

        expected_samples = 400 + 80 * n_symbols

        if total_samples != expected_samples:

            self.invalid_feedback += 1
            return

        signature = (
            frame_bytes,
            encoding,
            total_samples
        )

        # Learn length from first valid feedback
        if self.learned_signature is None:

            self.learned_signature = signature
            self.learned_length = total_samples

        # Detect changes in frame configuration
        elif signature != self.learned_signature:

            self.length_mismatches += 1
            self.dynamic_suspended = True
            self.current_frame_limit = self.max_samples

            print(
                "\nWARNING: Different frame length detected."
                "\nDynamic mode suspended.\n",
                flush=True
            )

        suggested_limit = min(
            self.max_samples,
            total_samples + self.safety_margin
        )

        print(
            "\n===== FRAME LENGTH FEEDBACK =====\n"
            f"Feedback Number: {self.feedback_received}\n"
            f"Frame Bytes: {frame_bytes}\n"
            f"Encoding: {encoding}\n"
            f"Expected PPDU Samples: {total_samples}\n"
            f"Equalizer Offset: {equalizer_offset}\n"
            f"Current State: {self.state}\n"
            f"Current Detection: {self.frame_detections}\n"
            f"Current Copied Samples: {self.copied}\n"
            f"Suggested Limit: {suggested_limit}\n"
            f"Current Frame Limit: {self.current_frame_limit}\n"
            "Feedback Mode: Learned length for next frames\n",
            flush=True
        )

    # ------------------------------------------
    # Select forwarding limit
    # ------------------------------------------

    def select_frame_limit(self):

        self.current_frame_limit = self.max_samples

        if (
            self.dynamic_enabled
            and not self.dynamic_suspended
            and self.learned_length is not None
        ):

            self.current_frame_limit = min(
                self.max_samples,
                self.learned_length + self.safety_margin
            )

            self.dynamic_frames += 1

        print(
            f"\nDetection: {self.frame_detections}"
            f"\nForwarding Limit: {self.current_frame_limit}\n",
            flush=True
        )

    # ------------------------------------------
    # Insert synchronization tag
    # ------------------------------------------

    def insert_start_tag(self, offset):

        self.add_item_tag(
            0,
            int(self.nitems_written(0) + offset),
            pmt.intern("wifi_start"),
            pmt.from_double(float(self.freq_offset)),
            pmt.intern("Custom Sync Short")
        )

    def general_work(
        self,
        input_items,
        output_items
    ):

        signal = input_items[0]
        correlation = input_items[1]
        metric = input_items[2]

        output = output_items[0]

        ninput = min(
            len(signal),
            len(correlation),
            len(metric)
        )

        noutput = len(output)

        # ------------------------------------------
        # SEARCH state
        # ------------------------------------------

        if self.state == "SEARCH":

            i = 0

            while i < ninput:

                if metric[i] > self.threshold:

                    if self.plateau < self.min_plateau:

                        self.plateau += 1

                    else:

                        self.state = "COPY"
                        self.copied = 0
                        self.plateau = 0

                        self.freq_offset = (
                            np.angle(correlation[i]) / 16.0
                        )

                        self.frame_detections += 1

                        self.select_frame_limit()
                        self.insert_start_tag(0)

                        break

                else:

                    self.plateau = 0

                i += 1

            self.input_samples += i
            self.discarded_samples += i

            self.consume_each(i)

            return 0

        # ------------------------------------------
        # COPY state
        # ------------------------------------------

        if self.state == "COPY":

            o = 0

            while (
                o < ninput
                and o < noutput
                and self.copied < self.current_frame_limit
            ):

                if metric[o] > self.threshold:

                    if self.plateau < self.min_plateau:

                        self.plateau += 1

                    elif self.copied > self.min_gap:

                        self.copied = 0
                        self.plateau = 0

                        self.freq_offset = (
                            np.angle(correlation[o]) / 16.0
                        )

                        self.frame_detections += 1
                        self.back_to_back_detections += 1

                        self.select_frame_limit()
                        self.insert_start_tag(o)

                        break

                else:

                    self.plateau = 0

                # Coarse CFO correction
                output[o] = signal[o] * np.exp(
                    -1j * self.freq_offset * self.copied
                )

                o += 1
                self.copied += 1

            # Dynamic or fixed forwarding limit
            if self.copied >= self.current_frame_limit:

                if self.current_frame_limit < self.max_samples:

                    self.dynamic_stops += 1

                    print(
                        "\n===== DYNAMIC FRAME STOP =====\n"
                        f"Detection: {self.frame_detections}\n"
                        f"Forwarded Frame Samples: {self.copied}\n"
                        f"Frame Limit: {self.current_frame_limit}\n",
                        flush=True
                    )

                else:

                    self.max_samples_reached += 1

                self.state = "SEARCH"
                self.plateau = 0

            self.input_samples += o
            self.forwarded_samples += o

            self.consume_each(o)

            return o

        return 0

    # ------------------------------------------
    # Final statistics
    # ------------------------------------------

    def stop(self):

        if self.input_samples > 0:

            forwarding_ratio = (
                100.0 * self.forwarded_samples
                / self.input_samples
            )

            discard_ratio = (
                100.0 * self.discarded_samples
                / self.input_samples
            )

        else:

            forwarding_ratio = 0.0
            discard_ratio = 0.0

        sample_balance = (
            self.input_samples
            == self.forwarded_samples
            + self.discarded_samples
        )

        print(
            "\n===== CUSTOM SYNC SHORT STATISTICS =====\n"
            f"Input Samples: {self.input_samples}\n"
            f"Forwarded Samples: {self.forwarded_samples}\n"
            f"Discarded Samples: {self.discarded_samples}\n"
            f"Frame Detections: {self.frame_detections}\n"
            f"Back-to-Back Detections: "
            f"{self.back_to_back_detections}\n"
            f"Max Samples Reached: {self.max_samples_reached}\n"
            f"Forwarding Ratio: {forwarding_ratio:.2f}%\n"
            f"Discard Ratio: {discard_ratio:.2f}%\n"
            f"Sample Balance Valid: {sample_balance}\n"
            f"Feedback Messages Received: {self.feedback_received}\n"
            f"Invalid Feedback Messages: {self.invalid_feedback}\n"
            f"Dynamic Frames: {self.dynamic_frames}\n"
            f"Dynamic Stops: {self.dynamic_stops}\n"
            f"Length Mismatches: {self.length_mismatches}\n"
            f"Dynamic Suspended: {self.dynamic_suspended}\n"
            "=========================================\n",
            flush=True
        )

        return True
