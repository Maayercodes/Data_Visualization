# Part C — The Interaction Contract

**Interactive Artifact:** `partC_interactive.html` (Rebuilding Task B's daily boardings trend series)  
**Static Default Export:** `partC_default.png` (300 DPI)  

---

### 1. The Default State (What the View Says Before Anyone Touches It)
> **Before any control is touched, the screen demonstrates that Metro ridership expanded +99.5% over eighteen months to overtake Bus as the federation's primary passenger transit backbone, while explicitly highlighting a 14-day February SCADA telemetry failure and late-September reporting gaps to prevent readers from confusing missing data with passenger demand collapse.**

---

### 2. The Controls: Scope, State Invariance, and Reset Guarantees

| Control Component | What It Changes | What It Does NOT Change | Way Back (Reset Mechanism) |
|---|---|---|---|
| **Modal Legend Filter** | Toggles visibility of individual transit series (`Metro`, `BRT`, `Bus`, `Ferry`). Single click toggles; double-click isolates a single mode for solo inspection. | Does not recalculate time windows, alter rolling averages, or modify the Y-axis baseline origin (which remains locked at zero). | Double-click any legend item to restore all four modes simultaneously. |
| **Date Range Slider & Buttons** | Zooms and pans the temporal window (`1M`, `3M`, `6M`, `1Y`, `Full`). | Does not resample or re-index the underlying daily flow data; gap breaks remain locked to their calendar timestamps. | Click the **`Full Window (Reset)`** button on the selector bar to snap back to the full 18-month view. |
| **Hover Data Tooltip** | Displays date, mode, exact unrounded raw daily boardings, 7-day smoothed average, and scheduled departures operated. | Read-only inspection; leaves underlying chart layout and series scales unchanged. | Move mouse cursor away from the plotting canvas. |

---

### 3. The Things the Controls Must Not Invite (Analytical Safety Guards)

An interaction is an argument handed to the reader. To prevent readers from reaching false conclusions, two structural safeguards were designed into the control interface:

#### Guard 1: Preventing the Overlap Double-Counting Fallacy
- **The Risk:** In transit networks, routes serve multiple districts (mean **2.56 districts/route**). If a reader filters on district transit numbers and sums them up, they produce **2,704,739,571 boardings** — which is **3.096× the actual network total (873,564,820 boardings)** (`dashlib.overlap_factor()`).
- **Our Safeguard:** The interactive control operates strictly on **mode-level network flows** (`ridership_daily`), where categories are mutually exclusive. It deliberately refuses to provide a multi-district summation filter without an automated deduplication warning, ensuring readers cannot inadvertently triple-count passengers.

#### Guard 2: Guarding the 14-Day Outage and Partial September Period
- **The Risk:** When zooming into February 2026, a reader might assume Metro ridership collapsed to zero from 2026-02-09 to 2026-02-22. Similarly, zooming into late September 2026 shows Bus and Ferry lines plummeting, inviting the false claim that surface transit went bankrupt.
- **Our Safeguard:** Both periods are **permanently shaded and labeled directly on the canvas**. The red-shaded box explicitly alerts the reader: *"14-Day Metro SCADA Blackout (Not 0 riders)"*, and the grey-shaded September band declares *"Partial Reporting Period (Bus/Ferry unfiled)"*. These warning layers persist at all zoom levels, ensuring that no user-selected window can obscure the underlying data defect.
