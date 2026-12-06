from gnuradio import gr
import pmt
import threading


class blk(gr.basic_block):

    def __init__(self, payload_size=1500,
                 num_frames=100, interval_ms=100):

        gr.basic_block.__init__(
            self,
            name="Controlled Frame Generator",
            in_sig=None,
            out_sig=None
        )

        self.payload_size = int(payload_size)
        self.num_frames = int(num_frames)
        self.interval_ms = float(interval_ms)

        self.stop_event = threading.Event()
        self.thread = None

        self.message_port_register_out(
            pmt.intern("out")
        )

    def start(self):

        self.stop_event.clear()

        self.thread = threading.Thread(
            target=self.generate_frames,
            daemon=True
        )

        self.thread.start()

        return True

    def generate_frames(self):

        # Allow the flowgraph to initialize
        if self.stop_event.wait(1.0):
            return

        print("\n===== TRANSMISSION STARTED =====")
        print(f"Payload size: {self.payload_size} bytes")
        print(f"Number of frames: {self.num_frames}",
              flush=True)

        count = 0

        for i in range(self.num_frames):

            if self.stop_event.is_set():
                break

            payload = pmt.intern(
                "x" * self.payload_size
            )

            self.message_port_pub(
                pmt.intern("out"),
                payload
            )

            count += 1

            if self.stop_event.wait(
                self.interval_ms / 1000.0
            ):
                break

        print("\n===== GENERATION FINISHED =====")
        print(f"Messages generated: {count}",
              flush=True)

    def stop(self):

        self.stop_event.set()

        if self.thread is not None:
            self.thread.join()

        return True