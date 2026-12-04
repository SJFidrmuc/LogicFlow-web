+++
title = "Features"
description = "What LogicFlow can do: schematic editor, simulation mode, gates, flip-flops, function blocks, subcircuits, component libraries, timing diagram, truth table and image export."
[extra]
nadpis = "What LogicFlow can do"
podnadpis = "Digital electronics from gates to counters, registers and your own component libraries"
+++

The overview matches the released version 0.4. What comes next is on the [Development](@/vyvoj.md) page.

{% funkce(nadpis="Schematic editor", ikona="znacky", obrazek="snimek-navrh.png", alt="Design workspace with a context menu in the schematic") %}
Add components from the Component library, with <kbd>Shift</kbd>+<kbd>A</kbd> or with a **right-click** right where you want them, and drag a wire from a pin. The context menu offers what can be done with each component – toggle, change the number of inputs, rotate, duplicate, delete. **Copy and paste** (<kbd>Ctrl</kbd>+<kbd>C</kbd> / <kbd>Ctrl</kbd>+<kbd>V</kbd>) works even between two projects, and everything can be undone.

European symbols according to IEC 60617-12 (a rectangle with &, ≥1, =1 and negation indicators) are the default; American ANSI/IEEE Std 91 distinctive shapes are under View → Symbols.
{% end %}

{% funkce(nadpis="Components", ikona="pamet") %}
- **Inputs:** switch, push button, constants 0 and 1, **VCC** and **GND** power symbols, clock generator 0.1–100 Hz
- **Gates:** BUF, NOT, AND, OR, NAND, NOR, XOR, XNOR with 2 to 8 inputs
- **Flip-flops:** RS, level-triggered D, edge-triggered D, JK and T, with Q and Q̄ outputs
- **Function blocks:** multiplexer, decoder and demultiplexer, priority encoder, adder, comparator, BCD to 7-segment decoder, up/down counter, register and shift register with adjustable width
- **Outputs:** LEDs in five colours, LED with anode and cathode (lights like a real diode), seven-segment display, hexadecimal display

Press <kbd>Tab</kbd> on any function block to see its **internal gate-level circuit** – down to a D flip-flop made of six NAND gates – and step through it.
{% end %}

{% funkce(nadpis="Edit mode and simulation mode", ikona="simulace", obrazek="snimek-simulace.png", alt="Simulation mode with a counter timing diagram") %}
Like in DigitalWorks: <kbd>F5</kbd> starts the simulation and locks the schematic, so students cannot break it by accident – only switches, buttons and clocks work. <kbd>Esc</kbd> returns to editing and keeps the circuit state.

The simulation includes gate delays. Wires carrying logic 1 light up; besides 0 and 1 the simulator shows the undefined value X and the unconnected input Z, and detects oscillation and **power short circuits**. Slow the simulation down to one tenth or speed it up ten times, step by clock edges or whole periods, and watch the timing diagram.
{% end %}

{% funkce(nadpis="Subcircuits and component libraries", ikona="podobvody", obrazek="snimek-podobvody.png", alt="Full adder built from two subcircuits") %}
Use a finished circuit as a block in another one – two half adders make a full adder. A subcircuit can also be created **from a selection** (<kbd>Ctrl</kbd>+<kbd>G</kbd>) or **imported from a file** (<kbd>Ctrl</kbd>+<kbd>I</kbd>). <kbd>Tab</kbd> opens it and returns. The whole project is a single file.

**Component libraries:** the built-in teaching library *Digital electronics – teaching elements* has 36 circuits (gates from NAND and NOR, multiplexers, Gray code converters, adders, counters, traffic lights, alarm…). Save your own subcircuits to a **personal library** or a **shared folder** for the whole class and insert them into any project.
{% end %}

{% funkce(nadpis="Images for worksheets and light theme", ikona="bez-instalace", obrazek="snimek-svetly.png", alt="LogicFlow in the light theme") %}
Export the schematic or a selection as **PNG or SVG** (<kbd>Ctrl</kbd>+<kbd>E</kbd>) – light style for documents, greyscale for printing, up to 300 DPI – or copy it straight to the clipboard for Word or PowerPoint. The truth table can be copied as text. The **light theme** suits projectors in bright classrooms; the theme can also follow the system.
{% end %}

{% funkce(nadpis="Interface, languages and help", ikona="cesky", obrazek="snimek-napoveda.png", alt="Help with pictures next to the schematic") %}
The window is split into areas like in Blender: schematic, properties, hierarchy, timing diagram or help side by side. The help (<kbd>F1</kbd>) with pictures and tables is the same as the <a href="/napoveda/en/" target="_blank" rel="noopener">help on the web</a>. The interface is in English and Czech, and further languages can be added with **language packs** (the program creates a translation template). LogicFlow tells you when a new version is available (can be turned off in Settings).
{% end %}

{% funkce(nadpis="Files and examples", ikona="platformy") %}
Circuits are saved as `.logicflow` files – readable text (JSON) that opens on every system. **Circuit properties** keep the title, authors, description and licence inside the file. Example circuits are built in, and more are in the [Circuit library](@/knihovna.md).
{% end %}
