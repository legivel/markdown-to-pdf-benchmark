---
title: "Ardleigh Grid formulas"
document_title: "Ardleigh Grid formulas"
lang: en-GB
language: en-GB
---

# Ardleigh Grid formulas

Reference ZQ21-MATH.

Every statement is priced the same way. For a supply with units $u$ at unit rate $r$, a standing charge $s$ for each of $d$ days and tax at rate $t$, the charge for the period is

$$ C = (1 + t)\left( u \cdot r + d \cdot s \right) $$

$$ \frac{128 \times 1.02264 \times 39.4}{3.6} = 1432.6 $$

## 15. How the figures are worked out

The pricing team keeps the formulas behind the statement and the report in one place, so that the contact centre, the board and the regulator read the same arithmetic. Document reference ZQ12-MATH.

### 15.1 Gas units

A gas reading in cubic metres $V$ becomes kilowatt hours with the volume correction factor $k = 1.02264$ and the calorific value $\mathrm{CV}$ of the area:

$$ E_{\mathrm{gas}} = \frac{V \cdot k \cdot \mathrm{CV}}{3.6} $$

### 15.2 Charges for a period

For each supply $j$ with units $u_j$, unit rate $r_j$ and standing charge $s_j$ over $d$ days, the charges before and after tax at rate $t$ are

$$ C_{\mathrm{net}} = \sum_{j=1}^{2} \left( u_j r_j + d\, s_j \right), \qquad C = (1 + t)\, C_{\mathrm{net}} $$

### 15.3 Estimated reads

When no read arrives, the units for the period come from the annual profile of the property. With an annual consumption $A$ and the share $p_m$ of the year that falls in month $m$, the estimate is $\hat{u}_m = A \cdot p_m$, where $\sum_{m=1}^{12} p_m = 1$.

### 15.4 The share of remote reads

The remote read share over $n$ scheduled reads with $x$ remote is $\hat{p} = x / n$. Its 95 per cent interval, used in the board report, is

$$ \hat{p} \pm 1.96 \sqrt{\frac{\hat{p}\,(1 - \hat{p})}{n}} $$

For March, $n = 1{,}421{,}000$ and $\hat{p} = 0.984$, so the interval is about $\pm 0.0002$.

### 15.5 When an objection is allowed

With a balance $b$ in pounds and its age $a$ in days, the switch procedure allows an objection only when both conditions hold:

$$ \mathrm{object}(b, a) = \begin{cases} 1 & b > 500 \text{ and } a > 28 \\ 0 & \text{otherwise} \end{cases} $$

### 15.6 Programme run rate

With $N$ meters left to fit and $T$ months left, the monthly rate the plan needs is $N / T$. For domestic meters on 31 March 2026, $N = 441{,}000$ and $T = 21$, so the plan needs $21{,}000$ a month. The headroom of the March rate $R$ is

$$ h = \frac{R - N/T}{N/T} = \frac{23{,}100 - 21{,}000}{21{,}000} = 0.10 $$

### 15.7 Region weights

The three regions are weighted by their remaining meters when the board report quotes one programme figure:

$$ w = \begin{pmatrix} w_1 \\ w_2 \\ w_3 \end{pmatrix} = \frac{1}{441} \begin{pmatrix} 162 \\ 151 \\ 128 \end{pmatrix}, \qquad \sum_{i=1}^{3} w_i = 1 $$
