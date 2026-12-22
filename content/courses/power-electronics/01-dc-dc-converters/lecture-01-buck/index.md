---
title: "Lecture 1: Buck Converter"
summary: Volt-second balance, the buck conversion ratio, and sizing the inductor and capacitor.
date: 2026-12-18
weight: 1

# Slides shown in a viewer at the top + Download button (file lives in this folder)
pdf: slides.pdf
# pdf_collapsed: true      # start the viewer folded

# Extra buttons under the title (optional)
materials:
  - name: Problem set
    url: slides.pdf
  - name: Simulation files
    url: https://github.com/

number_sections: true      # 1, 1.1, ... on headings and in the table of contents
---

> [!NOTE]
> This is an example page. Replace it with your own lecture notes, and `slides.pdf` with your slides.

## Circuit and switching states

The buck converter steps a DC voltage down. A switch (MOSFET) and a diode alternate between two states every switching period $T_s$.

![Buck converter: MOSFET switch (gate signal q), diode, inductor L, output capacitor C and load R](buck.svg "Buck converter. The switch and diode form a switching power pole; node A swings between $V_{in}$ and 0.")

The two states are:

- **State 1** ($0 < t < DT_s$): the switch is on, the inductor sees $V_{in} - V_{out}$.
- **State 2** ($DT_s < t < T_s$): the switch is off, the diode conducts, the inductor sees $-V_{out}$.

### Duty cycle

The duty cycle $D$ is the fraction of the period the switch is on, $0 \le D \le 1$.

## Volt-second balance

In steady state the average inductor voltage over one switching period is zero (**volt-second balance**).

$$
D\,(V_{in} - V_{out}) + (1-D)(-V_{out}) = 0 \quad\Rightarrow\quad V_{out} = D\,V_{in}
$$

### Charge balance

By the same argument the average capacitor current is zero, so the average inductor current equals the load current $I_L = V_{out}/R$.

## Inductor ripple

$$
\Delta i_L = \frac{(V_{in}-V_{out})\,D\,T_s}{L}
$$

Pick $L$ so that the peak-to-peak ripple is 20–40 % of the full-load current.

## Output capacitor

$$
\Delta v_{out} = \frac{\Delta i_L}{8\,f_s\,C}
$$

## Worked example (slides 2–3)

A PDF can also be placed anywhere in the text, opened at a given page:

{{< pdf src="slides.pdf" page="2" height="480px" title="Derivation slides" >}}

## Summary

| Quantity | Expression |
|---|---|
| Conversion ratio | $V_{out} = D V_{in}$ |
| Inductor ripple | $\Delta i_L = (V_{in}-V_{out}) D T_s / L$ |
| Output ripple | $\Delta v_{out} = \Delta i_L / (8 f_s C)$ |
