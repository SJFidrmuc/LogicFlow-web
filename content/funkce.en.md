+++
title = "Features"
description = "What LogicFlow can do: schematic editor, gates, flip-flops, function blocks, subcircuits, simulation, timing diagram and truth table."
[extra]
nadpis = "What LogicFlow can do"
podnadpis = "Digital electronics from gates to counters, registers and your own blocks"
+++

The overview below matches the released version. What is new in development is on the [Development](@/vyvoj.md) page.

{% funkce(nadpis="Schematic editor", ikona="znacky", obrazek="snimek-navrh.png", alt="Design workspace with a schematic") %}
Add components from the Component library or with <kbd>Shift</kbd>+<kbd>A</kbd>, drag a wire from a pin. Wires follow when you move a component. Zoom, rotate, duplicate and undo everything.

European symbols according to IEC 60617-12 (a rectangle with &, ≥1, =1 and negation indicators) are the default; American ANSI/IEEE Std 91 distinctive shapes are under View → Symbols.
{% end %}

{% funkce(nadpis="Components", ikona="pamet") %}
- **Inputs:** switch, push button, constants 0 and 1, clock generator 0.2–10 Hz
- **Gates:** BUF, NOT, AND, OR, NAND, NOR, XOR, XNOR with 2 to 8 inputs
- **Flip-flops:** RS, level-triggered D, edge-triggered D, JK and T, with Q and Q̄ outputs
- **Function blocks:** multiplexer, decoder and demultiplexer, priority encoder, adder, comparator, BCD to 7-segment decoder, up/down counter, register and shift register with adjustable width
- **Outputs:** LED, seven-segment display, hexadecimal display
{% end %}

{% funkce(nadpis="Subcircuits", ikona="podobvody", obrazek="snimek-podobvody.png", alt="Full adder built from two subcircuits") %}
Use a finished circuit as a block in another one – two half adders make a full adder. <kbd>Tab</kbd> opens a subcircuit and returns. The whole project, including subcircuits, is a single file.
{% end %}

{% funkce(nadpis="Simulation and analysis", ikona="simulace", obrazek="snimek-simulace.png", alt="Counter simulation with a timing diagram") %}
Real-time simulation with gate delays. Besides 0 and 1 the simulator shows the undefined value X and the unconnected input Z, detects oscillation and keeps the state of flip-flops built from gates. Step clock cycle by clock cycle, watch the timing diagram and let the program compute the truth table.
{% end %}

{% funkce(nadpis="Files and examples", ikona="bez-instalace") %}
Circuits are saved as `.logicflow` files – readable text (JSON) that opens on every system. Example circuits are built in, and more are in the [Circuit library](@/knihovna.md). The full <a href="/napoveda/en/" target="_blank" rel="noopener">help</a> is also on the web.
{% end %}
