
import numpy as np
from gnuradio import gr
import pmt
import math


class blk(gr.sync_block):

    def __init__(self):

        gr.sync_block.__init__(
            self,
            name="Frame Length Calculator",
            in_sig=[(np.uint8, 48)],
            out_sig=None
        )

        # Data bits per OFDM symbol
        self.n_dbps = {
            0: 24,
            1: 36,
            2: 48,
            3: 72,
            4: 96,
            5: 144,
            6: 192,
            7: 216
        }

        self.count = 0

        self.message_port_register_out(
            pmt.intern("frame_info")
        )

    def start(self):

        self.count = 0

        return True

    def work(self, input_items, output_items):

        nitems = len(input_items[0])

        tags = self.get_tags_in_window(
            0, 0, nitems
        )

        frames = {}

        # Group tags belonging to the same frame
        for tag in tags:

            key = pmt.symbol_to_string(tag.key)

            if key not in ["frame bytes", "encoding"]:
                continue

            offset = int(tag.offset)

            if offset not in frames:
                frames[offset] = {}

            frames[offset][key] = int(
                pmt.to_python(tag.value)
            )

        for offset, info in sorted(frames.items()):

            if (
                "frame bytes" not in info
                or "encoding" not in info
            ):
                continue

            frame_bytes = info["frame bytes"]
            encoding = info["encoding"]

            if encoding not in self.n_dbps:
                continue

            if not 0 <= frame_bytes <= 4095:
                continue

            n_dbps = self.n_dbps[encoding]

            # Number of DATA OFDM symbols
            n_symbols = math.ceil(
                (16 + 8 * frame_bytes + 6) / n_dbps
            )

            # Number of DATA samples
            data_samples = 80 * n_symbols

            # Nominal PPDU length
            total_samples = 400 + data_samples

            self.count += 1

            print(
                f"\n===== FRAME LENGTH =====\n"
                f"Frame: {self.count}\n"
                f"Tag Offset: {offset}\n"
                f"Frame Bytes: {frame_bytes}\n"
                f"Encoding: {encoding}\n"
                f"N_DBPS: {n_dbps}\n"
                f"OFDM Symbols: {n_symbols}\n"
                f"DATA Samples: {data_samples}\n"
                f"Total PPDU Samples: {total_samples}\n",
                flush=True
            )

            # Prepare frame information message
            message = pmt.make_dict()

            values = {
                "frame_bytes": frame_bytes,
                "encoding": encoding,
                "n_symbols": n_symbols,
                "data_samples": data_samples,
                "total_samples": total_samples,
                "equalizer_offset": offset
            }

            for key, value in values.items():

                message = pmt.dict_add(
                    message,
                    pmt.intern(key),
                    pmt.from_long(value)
                )

            self.message_port_pub(
                pmt.intern("frame_info"),
                message
            )

        return nitems
