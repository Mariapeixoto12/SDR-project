
from gnuradio import gr
import pmt


class blk(gr.basic_block):

    def __init__(self):
        gr.basic_block.__init__(
            self,
            name="MAC Frame Counter",
            in_sig=None,
            out_sig=None
        )

        self.count = 0

        self.message_port_register_in(pmt.intern("frame"))

        self.set_msg_handler(
            pmt.intern("frame"),
            self.handle_frame
        )

    def handle_frame(self, msg):
        if not pmt.is_pair(msg):
            return

        self.count += 1

        print(
            f"Valid MAC frames: {self.count}",
            flush=True
        )
