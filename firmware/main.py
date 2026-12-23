print("Starting")

import board

import usb_midi
import adafruit_midi
from adafruit_midi.note_on import NoteOn
from adafruit_midi.note_off import NoteOff
from adafruit_midi.control_change import ControlChange

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC, make_key, Key
from kmk.scanners import DiodeOrientation
from kmk.modules.midi import MidiKeys
from kmk.modules.layers import Layers
from kmk.modules.holdtap import HoldTap
from kmk.modules.encoder import EncoderHandler

encoder_handler = EncoderHandler()
keyboard = KMKKeyboard()
keyboard.modules.append(MidiKeys())
keyboard.modules.append(Layers())
keyboard.modules.append(HoldTap())
keyboard.modules.append(encoder_handler)
keyboard.col_pins = (board.GP1, board.GP2, board.GP3, board.GP4)
keyboard.row_pins = (board.GP5, board.GP6, board.GP7, board.GP8, board.GP9, board.GP10)
keyboard.diode_orientation = DiodeOrientation.ROW2COL

midi = adafruit_midi.MIDI(midi_out=usb_midi.ports[1])

def midi_note_ch(note, velocity=127, channel=0):
    def on_press(key, keyboard, *args):
        midi.send(NoteOn(note, velocity), channel=channel)

    def on_release(key, keyboard, *args):
        midi.send(NoteOff(note, 0), channel=channel)

    return Key(on_press=on_press, on_release=on_release)

def midi_cc_ch(control, value, channel=0):
    def on_press(key, keyboard, *args):
        midi.send(ControlChange(control, value), channel=channel)

    return Key(on_press=on_press)

# Regular GPIO Encoder
encoder_handler.pins = (
    # regular direction encoder and a button
    (board.GP11, board.GP12, board.GP13,), # encoder #1 
    )

encoder_handler.map = [ (( KC.VOLD, KC.VOLU, KC.MUTE),)]


keyboard.keymap = [
[midi_note_ch(60, 127, channel=0),midi_note_ch(60, 127, channel=1),midi_note_ch(61, 127, channel=0),midi_note_ch(61, 127, channel=1)],
[midi_note_ch(62, 127, channel=0),midi_note_ch(62, 127, channel=1),midi_note_ch(63, 127, channel=0),midi_note_ch(63, 127, channel=1)],
[midi_note_ch(64, 127, channel=0),midi_note_ch(64, 127, channel=1),midi_note_ch(65, 127, channel=0),midi_note_ch(65, 127, channel=1)],
[midi_note_ch(66, 127, channel=0),midi_note_ch(66, 127, channel=1),midi_note_ch(67, 127, channel=0),midi_note_ch(67, 127, channel=1)],
[midi_note_ch(68, 127, channel=0),midi_note_ch(68, 127, channel=1),midi_note_ch(69, 127, channel=0),midi_note_ch(69, 127, channel=1)],
[midi_note_ch(70, 127, channel=0),midi_note_ch(70, 127, channel=1),midi_note_ch(71, 127, channel=0),midi_note_ch(71, 127, channel=1)]
]

if __name__ == '__main__':
    keyboard.go()