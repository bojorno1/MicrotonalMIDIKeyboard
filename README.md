<h1>Microtonal MIDI Keyboard</h1>
<img src="https://github.com/bojorno1/MicrotonalMIDIKeyboard/blob/main/images/midi%20keyboard%20pic.png" alt="image of a 3d visualization of the populated pcb">
<h2><em>the notes between the notes...</em></h2>
<br>
This is a microtonal MIDI keyboard, made for the Hack Club Half-Life project week 3/8.
<br>
Ever looked at a keyboard and thought, "Huh, isn't there more pitches in between what I can play?" Well think no longer! This microtonal keyboard acts as an easy way to experiment with microtonal music and music theory without unnatural keymappings!
This keyboard does this by adding extra keys for the keys C 1/4#, C 3/4#, D 1/4#, D 3/4#, and so on. This keyboard uses low-profile MX keys as its switches, which are set in a matrix as to save IO on the Waveshare ESP32-S3-Zero. There is also a rotary encoder present on the board for volume control and mute functions. Special keycaps for this board are 3D-Printable and are found in the Keycaps folder in this repository. This keyboard uses MIDI 1.0 to transmit the musical data from this keyboard. By default, the firmware is set to map the keyboard in a way so that the leftmost key on the keyboard is set as middle C (C4). The "normal" keys are sent on MIDI Channel 0, and the new keys (C 1/4#, C 3/4#, etc.) are sent on MIDI Channel 1, requiring a DAW that can be configured with Channel 1 set 50 cents higher. As for the order of these new keys, the pitches are set to ascend left-to-right, bottom-to-top. This means that, from bottom-to-top, the black keys are set in the order of quarter-sharp, sharp, then three-quarter-sharp.
<br>
Set up instructions will be available upon firmware completion. 
Please install <a href:"https://github.com/KMKfw/kmk_firmware/tree/main">KMK</a> and <a href:https://learn.adafruit.com/welcome-to-circuitpython/installing-circuitpython>Circuit Python</a> on your board. Then, find the main.py file in the firmware folder and copy it to the same directory as the boot.py file on the board.
<h4>Schematics available <a href="https://github.com/bojorno1/MicrotonalMIDIKeyboard/blob/main/pcb/schematic.pdf">here...</a></h4>
<h4>Keycap files available <a href="https://github.com/bojorno1/MicrotonalMIDIKeyboard/tree/main/keycaps">here...</a></h4>
<h4>Firmware available <a href="https://github.com/bojorno1/MicrotonalMIDIKeyboard/tree/main/firmware">here...</a></h4>
<img src="https://github.com/bojorno1/MicrotonalMIDIKeyboard/blob/main/images/midi%20keyboard%20front%20orthographic.png" alt="front orthographic of the board">
<img src="https://github.com/bojorno1/MicrotonalMIDIKeyboard/blob/main/images/midi%2520keyboard%2520back%2520orthographic.png" alt="back orthographic of the board">
