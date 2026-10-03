# Week 2 — Visual Perception: Notebooks Guide

Is folder mein 5 notebooks hain (`task1.ipynb` se `task5.ipynb`). Ye README batati hai ke unhein kaise chalana hai, experiment kaise karna hai, aur submit karne se pehle kya check karna hai.

---

## 1. Folder ka structure

Sab kuch ek hi folder mein rakho:

```
week2/assignments/
├── download_assignment_data.py
├── data/                      <- script khud banata hai
│   ├── stimuli_search.csv
│   ├── stimuli_gestalt.csv
│   ├── channel_trials.csv
│   ├── car_crashes.csv, tips.csv, iris.csv, gapminder.csv, diamonds.csv
├── task1.ipynb ... task5.ipynb
└── README.md
```

Notebooks `data/` folder ko apne saath wali jagah se dhoondte hain, is liye notebooks ko `download_assignment_data.py` ke barabar rakho.

## 2. Setup (sirf ek dafa)

```bash
pip install pandas numpy matplotlib seaborn jupyter ipykernel
cd week2/assignments
python3 download_assignment_data.py
```

**`SEED = 42` kabhi change mat karna**, warna automatic deduction hai.
Script chalne ke baad `data/` mein 8 files honi chahiyen.

## 3. Notebooks kaise chalane hain

VS Code ya Jupyter mein notebook kholo, **Python 3 kernel** chuno, aur cells upar se neeche chalao.

| Notebook | Topic | Real insaan chahiye? | Files jo banengi |
|---|---|---|---|
| `task1` | Preattentive attributes, visual search | Haan (18 trials) | `search_results.csv`, `task1_*.png` |
| `task2` | Gestalt principles | Haan (7 charts) | `gestalt_results.csv`, `task2_*.png` |
| `task3` | Cognitive load, data-ink | Nahi | `task3_*.png` |
| `task4` | Channel effectiveness | Haan (30 trials) | `channel_results.csv`, `task4_*.png` |
| `task5` | Capstone redesign | Haan (1 jumla) | `perception_redesign.png` (300 DPI) |

## 4. Experiment kaise karna hai (Tasks 1, 2, 4)

1. Kisi ek dost / flatmate / ghar wale ko bulao. Ek banda kaafi hai.
2. Experiment waala cell chalao. Jab tak CSV nahi bani, wo khud shuru ho jayega.
3. Chart cell ke output mein dikhega, aur upar ek input box aayega (VS Code mein screen ke upar).
4. Participant jawab bolta hai, aap box mein type karke **Enter** dabate ho.
   - Task 1: `y` ya `n` (target hai ya nahi). Time `time.perf_counter()` se khud record hota hai.
   - Task 2: groups ki tadad (number) aur wajah (ek jumla).
   - Task 4: percentage (0 se 100).
5. Khatam hone par CSV save ho jati hai. Dobara run karoge to experiment nahi chalega, CSV load hogi.

**Zaroori hidayaat**
- Jawab sirf participant ke hon. Apni taraf se numbers likhna = fake results = automatic deduction.
- **Escape mat dabao.** Results sirf akhir mein save hote hain; escape se cell cancel ho jata hai aur shuru se dobara karna padta hai.
- Task 1 mein har block se pehle participant ko target batao (screen par likha aayega).
- Task 5 mein participant ko sirf redesign dikhao (original nahi) aur uska ek jumla **hu-ba-hu** likho.
- Agar dobara experiment karna ho to us task ki CSV delete karo aur cell dobara chalao.

## 5. Aap ko khud kya bharna hai (✏️)

Notebooks mein jahan `✏️` aur `[...]` likha hai, wahan apni asli baat likho:

- participant ka naam (first name ya "a classmate"), kya poochha, unhone kya kaha
- apne slopes / errors / ranks ke asli numbers
- result theory ke khilaf aaye to wajah (kam trials, layout seekh liya, typing delay)
- Task 1 ka "apna conjunction chart" example
- Task 5 ka reader sentence aur "kya match kiya title se"

Draft sentences sirf shuruaat hain. Unhein apni zubaan mein likho aur apne numbers daalo.

## 6. Design ke faislay jo notebooks mein hain

- **Task 1:** brief 18 trials kehta hai, lekin 3 conditions x 5 set sizes x 2 = 30 banta hai. Isliye set sizes **9, 25, 49** liye (3 x 3 x 2 = 18). Ye notebook mein likha hua hai.
- **Task 2:** connection waala panel do dafa dikhta hai (pehle lines ke bagair, phir saath), taake pehla jawab bias na ho.
- **Task 4:** `s` (scatter ka size) value ke barabar hai, yaani area sahi encode hoti hai. Colour channel ke liye Blues ramp hai, rainbow nahi.
- **Titles:** Task 1 aur Task 4 ki titles aapke data se banti hain. Agar aapka result theory ke khilaf aaye to title us hisaab se badal jati hai.
- **Rules:** har chart `fig, ax = plt.subplots()` se bana hai. `plt` sirf `subplots()`, `close()` aur colour maps ke liye use hua hai.

## 7. Submit karne se pehle checklist

- [ ] `download_assignment_data.py` chalayi aur `SEED = 42` nahi badla
- [ ] Teeno experiments (Tasks 1, 2, 4) asli insaan par kiye
- [ ] Task 5 mein reader ka sentence hu-ba-hu likha
- [ ] Har `✏️` waali jagah apne numbers aur lafzon se bhari
- [ ] Har notebook mein **Kernel -> Restart & Run All** chalaya, koi error nahi
- [ ] Notebooks **outputs ke saath** save kiye
- [ ] `search_results.csv`, `channel_results.csv`, `perception_redesign.png` maujood hain
- [ ] Har `BAD EXAMPLE` chart ke title mein `BAD EXAMPLE` likha hai
- [ ] Jo samajh nahi aaya wo parh liya, review mein koi bhi line poochh sakta hai

## 8. Aam masail

| Masla | Hal |
|---|---|
| `FileNotFoundError: data/...` | Notebook `data/` folder ke barabar nahi hai, ya script nahi chali. |
| Input box bar bar aata hai | Ye experiment ka hissa hai. Chart dekho, jawab likho, Enter dabao. |
| Escape dabane ke baad error | Cell dobara chalao, experiment shuru se hoga. |
| Experiment dobara karna hai | Us task ki CSV delete karo aur cell dobara chalao. |
| Chart nazar nahi aa raha | Output cell ko neeche scroll karo. |
| `ModuleNotFoundError` | `pip install pandas numpy matplotlib seaborn jupyter ipykernel` dobara chalao. |