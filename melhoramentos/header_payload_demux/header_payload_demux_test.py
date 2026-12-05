#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: header_payload_demux_test
# GNU Radio version: 3.10.12.0

from PyQt5 import Qt
from gnuradio import qtgui
from gnuradio import blocks
import pmt
from gnuradio import digital
from gnuradio import fft
from gnuradio.fft import window
from gnuradio import gr
from gnuradio.filter import firdes
import sys
import signal
from PyQt5 import Qt
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
import header_payload_demux_test_epy_block_0 as epy_block_0  # embedded python block
import ieee802_11
import threading



class header_payload_demux_test(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "header_payload_demux_test", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("header_payload_demux_test")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except BaseException as exc:
            print(f"Qt GUI: Could not set Icon: {str(exc)}", file=sys.stderr)
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("gnuradio/flowgraphs", "header_payload_demux_test")

        try:
            geometry = self.settings.value("geometry")
            if geometry:
                self.restoreGeometry(geometry)
        except BaseException as exc:
            print(f"Qt GUI: Could not restore geometry: {str(exc)}", file=sys.stderr)
        self.flowgraph_started = threading.Event()

        ##################################################
        # Variables
        ##################################################
        self.samp_rate = samp_rate = 20000000
        self.playback_rate = playback_rate = 10000
        self.nwin = nwin = 48

        ##################################################
        # Blocks
        ##################################################

        self.playback = blocks.throttle( gr.sizeof_gr_complex*1, playback_rate, True, 0 if "auto" == "auto" else max( int(float(0.1) * playback_rate) if "auto" == "time" else int(0.1), 1) )
        self.normalize = blocks.divide_ff(1)
        self.multiply = blocks.multiply_vcc(1)
        self.magnitude = blocks.complex_to_mag(1)
        self.instant_power = blocks.complex_to_mag_squared(1)
        self.ieee802_11_sync_short_0 = ieee802_11.sync_short(0.8, 16, False, False)
        self.ieee802_11_sync_long_0 = ieee802_11.sync_long(320, False, False)
        self.ieee802_11_parse_mac_0 = ieee802_11.parse_mac(False, False)
        self.ieee802_11_frame_equalizer_0 = ieee802_11.frame_equalizer(ieee802_11.LMS, 2437000000, samp_rate, False, False)
        self.ieee802_11_decode_mac_0 = ieee802_11.decode_mac(False, False)
        self.file_source = blocks.file_source(gr.sizeof_gr_complex*1, 'C:\\Users\\Maria\\Desktop\\MESTRADO\\SDR\\week5\\week5_referencia.bin', False, 0, 0)
        self.file_source.set_begin_tag(pmt.PMT_NIL)
        self.fft_vxx_1 = fft.fft_vcc(64, True, window.rectangular(64), True, 1)
        self.epy_block_0 = epy_block_0.blk(equalizer="LMS", report_interval=5)
        self.digital_header_payload_demux_0 = digital.header_payload_demux(
            3,
            64,
            0,
            "frame_len",
            "wifi_start",
            True,
            gr.sizeof_gr_complex,
            "rx_time",
            samp_rate,
            [],
            0)
        self.delay_16_0 = blocks.delay(gr.sizeof_gr_complex*1, 320)
        self.delay_16 = blocks.delay(gr.sizeof_gr_complex*1, 16)
        self.conjugate = blocks.conjugate_cc()
        self.blocks_transcendental_0 = blocks.transcendental('sqrt', "float")
        self.blocks_tag_debug_3 = blocks.tag_debug(gr.sizeof_gr_complex*64, 'Demux Header', "")
        self.blocks_tag_debug_3.set_display(True)
        self.blocks_tag_debug_2 = blocks.tag_debug(gr.sizeof_gr_complex*64, 'Demux Payload', "")
        self.blocks_tag_debug_2.set_display(True)
        self.blocks_stream_to_vector_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, 64)
        self.blocks_multiply_xx_0 = blocks.multiply_vff(1)
        self.blocks_moving_average_xx_0_0 = blocks.moving_average_ff(nwin, 1, 4096, 1)
        self.blocks_moving_average_xx_0 = blocks.moving_average_cc(nwin, 1, 4096, 1)
        self.blocks_message_strobe_0 = blocks.message_strobe(pmt.dict_add(pmt.make_dict(), pmt.intern("frame_len"), pmt.from_long(14)), 100)
        self.blocks_delay_0 = blocks.delay(gr.sizeof_float*1, 16)
        self.avoid_zero = blocks.add_const_ff((1e-8))


        ##################################################
        # Connections
        ##################################################
        self.msg_connect((self.blocks_message_strobe_0, 'strobe'), (self.digital_header_payload_demux_0, 'header_data'))
        self.msg_connect((self.ieee802_11_decode_mac_0, 'out'), (self.epy_block_0, 'frame'))
        self.msg_connect((self.ieee802_11_decode_mac_0, 'out'), (self.ieee802_11_parse_mac_0, 'in'))
        self.connect((self.avoid_zero, 0), (self.normalize, 1))
        self.connect((self.blocks_delay_0, 0), (self.blocks_multiply_xx_0, 1))
        self.connect((self.blocks_moving_average_xx_0, 0), (self.ieee802_11_sync_short_0, 1))
        self.connect((self.blocks_moving_average_xx_0, 0), (self.magnitude, 0))
        self.connect((self.blocks_moving_average_xx_0_0, 0), (self.blocks_delay_0, 0))
        self.connect((self.blocks_moving_average_xx_0_0, 0), (self.blocks_multiply_xx_0, 0))
        self.connect((self.blocks_multiply_xx_0, 0), (self.blocks_transcendental_0, 0))
        self.connect((self.blocks_stream_to_vector_0, 0), (self.fft_vxx_1, 0))
        self.connect((self.blocks_transcendental_0, 0), (self.avoid_zero, 0))
        self.connect((self.conjugate, 0), (self.multiply, 1))
        self.connect((self.delay_16, 0), (self.conjugate, 0))
        self.connect((self.delay_16_0, 0), (self.ieee802_11_sync_long_0, 1))
        self.connect((self.digital_header_payload_demux_0, 1), (self.blocks_tag_debug_2, 0))
        self.connect((self.digital_header_payload_demux_0, 0), (self.blocks_tag_debug_3, 0))
        self.connect((self.fft_vxx_1, 0), (self.ieee802_11_frame_equalizer_0, 0))
        self.connect((self.file_source, 0), (self.playback, 0))
        self.connect((self.ieee802_11_frame_equalizer_0, 0), (self.ieee802_11_decode_mac_0, 0))
        self.connect((self.ieee802_11_sync_long_0, 0), (self.blocks_stream_to_vector_0, 0))
        self.connect((self.ieee802_11_sync_long_0, 0), (self.digital_header_payload_demux_0, 0))
        self.connect((self.ieee802_11_sync_short_0, 0), (self.delay_16_0, 0))
        self.connect((self.ieee802_11_sync_short_0, 0), (self.ieee802_11_sync_long_0, 0))
        self.connect((self.instant_power, 0), (self.blocks_moving_average_xx_0_0, 0))
        self.connect((self.magnitude, 0), (self.normalize, 0))
        self.connect((self.multiply, 0), (self.blocks_moving_average_xx_0, 0))
        self.connect((self.normalize, 0), (self.ieee802_11_sync_short_0, 2))
        self.connect((self.playback, 0), (self.delay_16, 0))
        self.connect((self.playback, 0), (self.ieee802_11_sync_short_0, 0))
        self.connect((self.playback, 0), (self.instant_power, 0))
        self.connect((self.playback, 0), (self.multiply, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("gnuradio/flowgraphs", "header_payload_demux_test")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.ieee802_11_frame_equalizer_0.set_bandwidth(self.samp_rate)

    def get_playback_rate(self):
        return self.playback_rate

    def set_playback_rate(self, playback_rate):
        self.playback_rate = playback_rate
        self.playback.set_sample_rate(self.playback_rate)

    def get_nwin(self):
        return self.nwin

    def set_nwin(self, nwin):
        self.nwin = nwin
        self.blocks_moving_average_xx_0.set_length_and_scale(self.nwin, 1)
        self.blocks_moving_average_xx_0_0.set_length_and_scale(self.nwin, 1)




def main(top_block_cls=header_payload_demux_test, options=None):

    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls()

    tb.start()
    tb.flowgraph_started.set()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
