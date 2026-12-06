#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: Interactive WiFi Receiver
# GNU Radio version: 3.10.12.0

from PyQt5 import Qt
from gnuradio import qtgui
from PyQt5.QtCore import QObject, pyqtSlot
from gnuradio import blocks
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
from gnuradio import iio
import ieee802_11
import interactive_receiver_epy_block_0 as epy_block_0  # embedded python block
import sip
import threading



class interactive_receiver(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "Interactive WiFi Receiver", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("Interactive WiFi Receiver")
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

        self.settings = Qt.QSettings("gnuradio/flowgraphs", "interactive_receiver")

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
        self.eq_algorithm = eq_algorithm = 1

        ##################################################
        # Blocks
        ##################################################

        # Create the options list
        self._eq_algorithm_options = [0, 1, 2, 3]
        # Create the labels list
        self._eq_algorithm_labels = ['LS', 'LMS', 'COMB', 'STA']
        # Create the combo box
        self._eq_algorithm_tool_bar = Qt.QToolBar(self)
        self._eq_algorithm_tool_bar.addWidget(Qt.QLabel("Equalization Algorithm" + ": "))
        self._eq_algorithm_combo_box = Qt.QComboBox()
        self._eq_algorithm_tool_bar.addWidget(self._eq_algorithm_combo_box)
        for _label in self._eq_algorithm_labels: self._eq_algorithm_combo_box.addItem(_label)
        self._eq_algorithm_callback = lambda i: Qt.QMetaObject.invokeMethod(self._eq_algorithm_combo_box, "setCurrentIndex", Qt.Q_ARG("int", self._eq_algorithm_options.index(i)))
        self._eq_algorithm_callback(self.eq_algorithm)
        self._eq_algorithm_combo_box.currentIndexChanged.connect(
            lambda i: self.set_eq_algorithm(self._eq_algorithm_options[i]))
        # Create the radio buttons
        self.top_layout.addWidget(self._eq_algorithm_tool_bar)
        self.time_plot = qtgui.time_sink_f(
            768, #size
            samp_rate, #samp_rate
            "Detecao de trama (gravacao Wi-Fi)", #name
            1, #number of inputs
            None # parent
        )
        self.time_plot.set_update_time(0.10)
        self.time_plot.set_y_axis(-0.1, 1.5)

        self.time_plot.set_y_label('Autocorrelacao normalizada', "")

        self.time_plot.enable_tags(False)
        self.time_plot.set_trigger_mode(qtgui.TRIG_MODE_NORM, qtgui.TRIG_SLOPE_POS, 0.8, 3e-6, 0, "")
        self.time_plot.enable_autoscale(False)
        self.time_plot.enable_grid(True)
        self.time_plot.enable_axis_labels(True)
        self.time_plot.enable_control_panel(False)
        self.time_plot.enable_stem_plot(False)


        labels = ['Correlacao', 'Signal 2', 'Signal 3', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(1):
            if len(labels[i]) == 0:
                self.time_plot.set_line_label(i, "Data {0}".format(i))
            else:
                self.time_plot.set_line_label(i, labels[i])
            self.time_plot.set_line_width(i, widths[i])
            self.time_plot.set_line_color(i, colors[i])
            self.time_plot.set_line_style(i, styles[i])
            self.time_plot.set_line_marker(i, markers[i])
            self.time_plot.set_line_alpha(i, alphas[i])

        self._time_plot_win = sip.wrapinstance(self.time_plot.qwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._time_plot_win)
        self.normalize = blocks.divide_ff(1)
        self.multiply = blocks.multiply_vcc(1)
        self.magnitude = blocks.complex_to_mag(1)
        self.instant_power = blocks.complex_to_mag_squared(1)
        self.iio_pluto_source_0 = iio.fmcomms2_source_fc32('usb:1.5.5' if 'usb:1.5.5' else iio.get_pluto_uri(), [True, True], 262144)
        self.iio_pluto_source_0.set_len_tag_key('packet_len')
        self.iio_pluto_source_0.set_frequency(2437000000)
        self.iio_pluto_source_0.set_samplerate(samp_rate)
        self.iio_pluto_source_0.set_gain_mode(0, 'slow_attack')
        self.iio_pluto_source_0.set_gain(0, 64)
        self.iio_pluto_source_0.set_quadrature(True)
        self.iio_pluto_source_0.set_rfdc(True)
        self.iio_pluto_source_0.set_bbdc(True)
        self.iio_pluto_source_0.set_filter_params('Auto', '', 0, 0)
        self.ieee802_11_sync_short_0 = ieee802_11.sync_short(0.8, 16, False, False)
        self.ieee802_11_sync_long_0 = ieee802_11.sync_long(320, False, False)
        self.ieee802_11_parse_mac_0 = ieee802_11.parse_mac(False, False)
        self.ieee802_11_frame_equalizer_0 = ieee802_11.frame_equalizer((ieee802_11.LS, ieee802_11.LMS, ieee802_11.COMB, ieee802_11.STA)[eq_algorithm], 2437000000, samp_rate, False, False)
        self.ieee802_11_decode_mac_0 = ieee802_11.decode_mac(False, False)
        self.fft_vxx_1 = fft.fft_vcc(64, True, window.rectangular(64), True, 1)
        self.epy_block_0 = epy_block_0.blk(equalizer=eq_algorithm, report_interval=5)
        self.delay_16_0 = blocks.delay(gr.sizeof_gr_complex*1, 320)
        self.delay_16 = blocks.delay(gr.sizeof_gr_complex*1, 16)
        self.conjugate = blocks.conjugate_cc()
        self.blocks_transcendental_0 = blocks.transcendental('sqrt', "float")
        self.blocks_stream_to_vector_0 = blocks.stream_to_vector(gr.sizeof_gr_complex*1, 64)
        self.blocks_multiply_xx_0 = blocks.multiply_vff(1)
        self.blocks_moving_average_xx_0_0 = blocks.moving_average_ff(nwin, 1, 4096, 1)
        self.blocks_moving_average_xx_0 = blocks.moving_average_cc(nwin, 1, 4096, 1)
        self.blocks_delay_0 = blocks.delay(gr.sizeof_float*1, 16)
        self.avoid_zero = blocks.add_const_ff((1e-8))


        ##################################################
        # Connections
        ##################################################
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
        self.connect((self.fft_vxx_1, 0), (self.ieee802_11_frame_equalizer_0, 0))
        self.connect((self.ieee802_11_frame_equalizer_0, 0), (self.ieee802_11_decode_mac_0, 0))
        self.connect((self.ieee802_11_sync_long_0, 0), (self.blocks_stream_to_vector_0, 0))
        self.connect((self.ieee802_11_sync_short_0, 0), (self.delay_16_0, 0))
        self.connect((self.ieee802_11_sync_short_0, 0), (self.ieee802_11_sync_long_0, 0))
        self.connect((self.iio_pluto_source_0, 0), (self.delay_16, 0))
        self.connect((self.iio_pluto_source_0, 0), (self.ieee802_11_sync_short_0, 0))
        self.connect((self.iio_pluto_source_0, 0), (self.instant_power, 0))
        self.connect((self.iio_pluto_source_0, 0), (self.multiply, 0))
        self.connect((self.instant_power, 0), (self.blocks_moving_average_xx_0_0, 0))
        self.connect((self.magnitude, 0), (self.normalize, 0))
        self.connect((self.multiply, 0), (self.blocks_moving_average_xx_0, 0))
        self.connect((self.normalize, 0), (self.ieee802_11_sync_short_0, 2))
        self.connect((self.normalize, 0), (self.time_plot, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("gnuradio/flowgraphs", "interactive_receiver")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.ieee802_11_frame_equalizer_0.set_bandwidth(self.samp_rate)
        self.iio_pluto_source_0.set_samplerate(self.samp_rate)
        self.time_plot.set_samp_rate(self.samp_rate)

    def get_playback_rate(self):
        return self.playback_rate

    def set_playback_rate(self, playback_rate):
        self.playback_rate = playback_rate

    def get_nwin(self):
        return self.nwin

    def set_nwin(self, nwin):
        self.nwin = nwin
        self.blocks_moving_average_xx_0.set_length_and_scale(self.nwin, 1)
        self.blocks_moving_average_xx_0_0.set_length_and_scale(self.nwin, 1)

    def get_eq_algorithm(self):
        return self.eq_algorithm

    def set_eq_algorithm(self, eq_algorithm):
        self.eq_algorithm = eq_algorithm
        self._eq_algorithm_callback(self.eq_algorithm)
        self.epy_block_0.equalizer = self.eq_algorithm
        self.ieee802_11_frame_equalizer_0.set_algorithm((ieee802_11.LS, ieee802_11.LMS, ieee802_11.COMB, ieee802_11.STA)[self.eq_algorithm])




def main(top_block_cls=interactive_receiver, options=None):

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
