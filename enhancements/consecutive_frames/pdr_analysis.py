#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: PDR - gravação com 10 tramas
# Description: Ensaio com uma contagem conhecida de tramas e ruído AWGN.
# GNU Radio version: 3.10.12.0

from gnuradio import blocks
import pmt
from gnuradio import channels
from gnuradio.filter import firdes
from gnuradio import fft
from gnuradio.fft import window
from gnuradio import filter
from gnuradio import gr
import sys
import signal
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
import ieee802_11
import pdr_analysis_epy_block_0 as epy_block_0  # embedded python block
import threading




class pdr_analysis(gr.top_block):

    def __init__(self):
        gr.top_block.__init__(self, "PDR - gravação com 10 tramas", catch_exceptions=True)
        self.flowgraph_started = threading.Event()

        ##################################################
        # Variables
        ##################################################
        self.tramas_enviadas = tramas_enviadas = 20
        self.snr_db = snr_db = 19
        self.signal_power = signal_power = 0.998104302
        self.samp_rate = samp_rate = 20000000
        self.playback_rate = playback_rate = 1000000
        self.nwin = nwin = 48
        self.awgn_on = awgn_on = False

        ##################################################
        # Blocks
        ##################################################

        self.sum_power = filter.fir_filter_fff(1, [1.0] * nwin)
        self.sum_power.declare_sample_delay(0)
        self.sum_correlation = filter.fir_filter_ccf(1, [1.0] * nwin)
        self.sum_correlation.declare_sample_delay(0)
        self.playback = blocks.throttle( gr.sizeof_gr_complex*1, playback_rate, True, 0 if "auto" == "auto" else max( int(float(0.1) * playback_rate) if "auto" == "time" else int(0.1), 1) )
        self.normalize = blocks.divide_ff(1)
        self.multiply = blocks.multiply_vcc(1)
        self.magnitude = blocks.complex_to_mag(1)
        self.instant_power = blocks.complex_to_mag_squared(1)
        self.ieee802_11_sync_short_0 = ieee802_11.sync_short(0.8, 16, False, False)
        self.ieee802_11_sync_long_0 = ieee802_11.sync_long(240, False, False)
        self.ieee802_11_parse_mac_0 = ieee802_11.parse_mac(False, False)
        self.ieee802_11_frame_equalizer_0 = ieee802_11.frame_equalizer(ieee802_11.LS, 2437000000, samp_rate, False, False)
        self.ieee802_11_decode_mac_0 = ieee802_11.decode_mac(False, False)
        self.file_source = blocks.file_source(gr.sizeof_gr_complex*1, 'C:\\Users\\Maria\\Desktop\\MESTRADO\\SDR\\enhancements\\frame_generation_sync\\bpsk_1500bytes_padded.bin', False, 0, 0)
        self.file_source.set_begin_tag(pmt.PMT_NIL)
        self.fft_vxx_1 = fft.fft_vcc(64, True, window.rectangular(64), True, 1)
        self.epy_block_0 = epy_block_0.blk(equalizer="LS", report_interval=5, tramas_enviadas=tramas_enviadas)
        self.delay_16_0 = blocks.delay(gr.sizeof_gr_complex*1, 240)
        self.delay_16 = blocks.delay(gr.sizeof_gr_complex*1, 16)
        self.conjugate = blocks.conjugate_cc()
        self.channels_channel_model_0 = channels.channel_model(
            noise_voltage=((signal_power / 10**(snr_db / 10))**0.5 if awgn_on else 0.0),
            frequency_offset=0.0,
            epsilon=1.0,
            taps=[1.0],
            noise_seed=42,
            block_tags=False)
        self.blocks_transcendental_0 = blocks.transcendental('sqrt', "float")
        self.blocks_tag_debug_signal_length = blocks.tag_debug(gr.sizeof_char*48, "SIGNAL - frame bytes", "frame bytes")
        self.blocks_tag_debug_signal_length.set_display(True)
        self.blocks_stream_to_vector_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, 64)
        self.blocks_multiply_xx_0 = blocks.multiply_vff(1)
        self.blocks_delay_0 = blocks.delay(gr.sizeof_float*1, 16)
        self.avoid_zero = blocks.add_const_ff((1e-8))


        ##################################################
        # Connections
        ##################################################
        self.msg_connect((self.ieee802_11_decode_mac_0, 'out'), (self.epy_block_0, 'frame'))
        self.msg_connect((self.ieee802_11_decode_mac_0, 'out'), (self.ieee802_11_parse_mac_0, 'in'))
        self.connect((self.avoid_zero, 0), (self.normalize, 1))
        self.connect((self.blocks_delay_0, 0), (self.blocks_multiply_xx_0, 1))
        self.connect((self.blocks_multiply_xx_0, 0), (self.blocks_transcendental_0, 0))
        self.connect((self.blocks_stream_to_vector_0, 0), (self.fft_vxx_1, 0))
        self.connect((self.blocks_transcendental_0, 0), (self.avoid_zero, 0))
        self.connect((self.channels_channel_model_0, 0), (self.delay_16, 0))
        self.connect((self.channels_channel_model_0, 0), (self.ieee802_11_sync_short_0, 0))
        self.connect((self.channels_channel_model_0, 0), (self.instant_power, 0))
        self.connect((self.channels_channel_model_0, 0), (self.multiply, 0))
        self.connect((self.conjugate, 0), (self.multiply, 1))
        self.connect((self.delay_16, 0), (self.conjugate, 0))
        self.connect((self.delay_16_0, 0), (self.ieee802_11_sync_long_0, 1))
        self.connect((self.fft_vxx_1, 0), (self.ieee802_11_frame_equalizer_0, 0))
        self.connect((self.file_source, 0), (self.playback, 0))
        self.connect((self.ieee802_11_frame_equalizer_0, 0), (self.blocks_tag_debug_signal_length, 0))
        self.connect((self.ieee802_11_frame_equalizer_0, 0), (self.ieee802_11_decode_mac_0, 0))
        self.connect((self.ieee802_11_sync_long_0, 0), (self.blocks_stream_to_vector_0, 0))
        self.connect((self.ieee802_11_sync_short_0, 0), (self.delay_16_0, 0))
        self.connect((self.ieee802_11_sync_short_0, 0), (self.ieee802_11_sync_long_0, 0))
        self.connect((self.instant_power, 0), (self.sum_power, 0))
        self.connect((self.magnitude, 0), (self.normalize, 0))
        self.connect((self.multiply, 0), (self.sum_correlation, 0))
        self.connect((self.normalize, 0), (self.ieee802_11_sync_short_0, 2))
        self.connect((self.playback, 0), (self.channels_channel_model_0, 0))
        self.connect((self.sum_correlation, 0), (self.ieee802_11_sync_short_0, 1))
        self.connect((self.sum_correlation, 0), (self.magnitude, 0))
        self.connect((self.sum_power, 0), (self.blocks_delay_0, 0))
        self.connect((self.sum_power, 0), (self.blocks_multiply_xx_0, 0))


    def get_tramas_enviadas(self):
        return self.tramas_enviadas

    def set_tramas_enviadas(self, tramas_enviadas):
        self.tramas_enviadas = tramas_enviadas
        self.epy_block_0.tramas_enviadas = self.tramas_enviadas

    def get_snr_db(self):
        return self.snr_db

    def set_snr_db(self, snr_db):
        self.snr_db = snr_db
        self.channels_channel_model_0.set_noise_voltage(((self.signal_power / 10**(self.snr_db / 10))**0.5 if self.awgn_on else 0.0))

    def get_signal_power(self):
        return self.signal_power

    def set_signal_power(self, signal_power):
        self.signal_power = signal_power
        self.channels_channel_model_0.set_noise_voltage(((self.signal_power / 10**(self.snr_db / 10))**0.5 if self.awgn_on else 0.0))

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
        self.sum_correlation.set_taps([1.0] * self.nwin)
        self.sum_power.set_taps([1.0] * self.nwin)

    def get_awgn_on(self):
        return self.awgn_on

    def set_awgn_on(self, awgn_on):
        self.awgn_on = awgn_on
        self.channels_channel_model_0.set_noise_voltage(((self.signal_power / 10**(self.snr_db / 10))**0.5 if self.awgn_on else 0.0))




def main(top_block_cls=pdr_analysis, options=None):
    tb = top_block_cls()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        sys.exit(0)

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    tb.start()
    tb.flowgraph_started.set()

    tb.wait()


if __name__ == '__main__':
    main()
