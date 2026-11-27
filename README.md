<h1>Microtonal MIDI Keyboard</h1>
<img src="https://github.com/bojorno1/MicrotonalMIDIKeyboard/blob/main/images/midi%20keyboard%20pic.png" alt="image of a 3d visualization of the populated pcb">
<h2><em>the notes between the notes...</em></h2>
<br>
This is a microtonal MIDI keyboard, made for the Hack Club Half-Life project week 3/8.
<br>
This keyboard adds extra keys for the keys C 1/4#, C 3/4#, D 1/4#, D 3/4#, and so on. This keyboard uses low-profile MX keys as its switches, which are set in a matrix as to save IO on the Waveshare ESP32-S3-Zero. There is also a rotary encoder present on the board for volume control and mute functions. Special keycaps for this board will be 3D-Printable and found in the Keycaps folder in this repository once created. This keyboard uses MIDI 1.0 to transmit the musical data from this keyboard. Please note that the data used for microtones in this keyboard may not be compatible with certain softwares.
<br>
Set up instructions will be available upon firmware completion. 
Please install <a href:"https://github.com/KMKfw/kmk_firmware/tree/main">KMK</a> and <a href:https://learn.adafruit.com/welcome-to-circuitpython/installing-circuitpython>Circuit Python</a> on your board. Then, find the main.py file in the firmware folder and copy it to the same directory as the boot.py file on the board.
<h4>Schematics available <a href="https://github.com/bojorno1/MicrotonalMIDIKeyboard/blob/main/pcb/schematic.pdf">here...</a></h4>
<h4>Keycap files available <a href="https://github.com/bojorno1/MicrotonalMIDIKeyboard/tree/main/keycaps">here...</a></h4>
<h4>Firmware available <a href="https://github.com/bojorno1/MicrotonalMIDIKeyboard/tree/main/firmware">here...</a></h4>
<img src="https://github.com/bojorno1/MicrotonalMIDIKeyboard/blob/main/images/midi%20keyboard%20front%20orthographic.png" alt="front orthographic of the board">
<img src="https://github.com/bojorno1/MicrotonalMIDIKeyboard/blob/main/images/midi%2520keyboard%2520back%2520orthographic.png" alt="back orthographic of the board">