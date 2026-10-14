# Week 1 — Notebooks guide

Files: `week1_task1.ipynb` ... `week1_task5.ipynb` (ek task, ek notebook). Is week mein **koi experiment ya insaan nahi chahiye**: sab kuch code se chalta hai.

## Setup
```bash
pip install pandas numpy matplotlib seaborn jupyter ipykernel
cd assignments
python3 download_assignment_data.py
```
Notebooks ko `data/` folder ke barabar rakho (jahan `datasaurus.csv`, `gapminder.csv`, `penguins.csv`, `mpg.csv`, `flights.csv` hain).

## Chalane ka tareeqa
1. Har notebook mein **Kernel -> Restart & Run All** karo. Koi error nahi aani chahiye.
2. Notebook **outputs ke saath** save karke submit karo.
3. Har chart ke neeche markdown mein "kyun ye chart" likha hai. Apni zubaan mein padh kar samajh lo, review mein koi bhi line poochh sakta hai.

## Kya hai kis task mein
| Task | Data | Charts |
|---|---|---|
| 1 | datasaurus | Summary table, 13-panel scatter grid, "kya zyada data stats ko trustworthy banata hai" ka jawab |
| 2 | gapminder | BAD EXAMPLE spaghetti, continent lines, highlight chart, histogram (linear vs log), amiron-gareebon ke gap ka chart |
| 3 | penguins | Missing values ka faisla, mass histogram, species facets, Simpson's paradox scatter, mass by species x sex |
| 4 | mpg | Q1 line, Q2 box plot, Q3 scatter, Q4 bar, Q5 two panels, aur sabse kamzor chart (Q3) ka redraw |
| 5 | flights | Date axis, trend line, seasonal chart, busiest month bar, report ka faisla, seasonal index chart |

## Marking guide ke hisaab se kya dhyan rakha gaya hai
- **Chart type + justification (30%):** har chart ke neeche "Why this chart" likha hai.
- **Title mein finding (25%):** titles data se banti hain, isliye numbers hamesha chart se match karte hain.
- **Data processing (25%):** penguins ke missing values (2 bina measurements, 11 bina sex) ka faisla likha hai aur har chart par n aur excluded rows likhe hain. mpg mein horsepower ke 6 missing values kisi chart mein use nahi hue, ye bhi likha hai.
- **Craft (20%):** bars zero se shuru, koi dual y-axis nahi, pie nahi, legend sirf jahan zaroori, baqi direct labels.
- **Deductions se bacha gaya:** dual axis nahi, truncated bars nahi, pie nahi, bade legend nahi (BAD EXAMPLE chart mein 142-entry legend jaanbujh kar hai aur title mein `BAD EXAMPLE` likha hai).

## Zaroori
- Jin jagahon par numbers ya observations hain (jaise "about 800 g", "15x se 38x"), wo data se check ho chuke hain, lekin apni zubaan mein dobara likhna behtar hai.
- Agar aapki files ke column naam ya values mukhtalif hon (jaise `sex` MALE/Male), code dono handle karta hai.
- Agar koi cell error de to error ka text mujhe bhej do.
