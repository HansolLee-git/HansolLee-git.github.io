"""Buck converter schematic -> content/courses/.../lecture-01-buck/buck.svg

Run from the repo root:  python tools/figures/buck.py
"""
from pathlib import Path
import schemdraw
import schemdraw.elements as elm

OUT = Path("content/courses/power-electronics/01-dc-dc-converters/lecture-01-buck/buck.svg")

schemdraw.config(fontsize=16, lw=1.6)
XS, XC, XR = 3.5, 7.5, 10.0          # switch/diode, capacitor, resistor columns
TOP = 5.5                             # top rail

with schemdraw.Drawing(show=False) as d:
    # input source on the left
    d.add(elm.Line().at((0, 0)).up(1.25))
    vin = d.add(elm.BatteryCell().up(2).reverse().label(("−", "$V_{in}$", "+"), loc="bottom", ofst=0.35))
    d.add(elm.Line().up().toy(TOP))
    top = d.add(elm.Line().right().tox(XS))
    d.add(elm.CurrentLabel(top=True, ofst=0.4, length=1.2).at(top).label("$i_{in}$"))

    # switch (n-MOSFET, drain on top rail), gate driven by q
    q = d.add(elm.NFet(bulk=False).reverse().anchor("drain").at((XS, TOP)))
    d.add(elm.Line().at(q.gate).left(0.6).label("$q$", loc="left"))
    ya = q.source[1] - 0.6
    d.add(elm.Line().at(q.source).toy(ya))
    a = d.add(elm.Dot().label("A", loc="left", ofst=(-0.15, 0.15)))

    # diode: anode on the ground rail, cathode at node A
    dio = d.add(elm.Diode().at((XS, 0)).up().toy(ya))
    d.add(elm.Gap().at((XS + 0.9, 0.3)).to((XS + 0.9, ya - 0.7)).label(("−", "$v_A$", "+")))

    # inductor
    d.add(elm.Line().at((XS, ya)).right(0.8))
    ind = d.add(elm.Inductor2(loops=3).right().tox(XC - 1.2)
                .label(("+", "$v_L$", "−"), loc="bottom", ofst=0.25))
    d.add(elm.CurrentLabel(top=True, ofst=0.55, length=1.2).at(ind).label("$i_L$"))
    d.add(elm.Line().right().tox(XC))
    d.add(elm.Dot())

    # output capacitor and load
    cap = d.add(elm.Capacitor().at((XC, ya)).down().toy(0))
    d.add(elm.CurrentLabel(top=False, ofst=0.45, length=1.0).at(cap).label("$i_C$"))
    d.add(elm.Line().at((XC, ya)).right().tox(XR))
    res = d.add(elm.Resistor().down().toy(0))
    d.add(elm.CurrentLabel(top=False, ofst=0.45, length=1.0).at(res).label("$I_o$"))
    d.add(elm.Gap().at((XR + 0.9, ya - 0.2)).to((XR + 0.9, 0.2)).label(("+", "$V_o$", "−")))

    # return rail
    d.add(elm.Line().at((XR, 0)).left().tox(0))
    d.add(elm.Dot().at((XC, 0)))
    d.add(elm.Dot().at((XS, 0)))

    d.save(str(OUT), transparent=True)
print("wrote", OUT)
