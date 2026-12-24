# Day 12: Project: usability test

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day12.png)

> How: open Day 12 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day12.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- One task, 3 real people
- Success, time, errors
- SUS score (68 = average)

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-uiux-ai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-uiux-ai.git` (first time only), then `%cd cbc-internship-uiux-ai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-12` (it is fine if it is already there).
3. Make the file `day-12/usability.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-12/usability.py`. Colab: start a new cell with the line `%%writefile day-12/usability.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-12/usability.py`. Colab: `!python day-12/usability.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day12.png`.
6. When you run it, it writes project/TEST.md and project/my_sessions.csv.
7. Test your prototype with 3 people and add their rows to project/my_sessions.csv; run again.
8. Finish `day-12/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day12.png` and add the line `![output](output_day12.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 12: Project: usability test"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-uiux-ai/tree/main/day-12 and check your files are there. Copy that address, paste it in the Day 12 box below and press Send. Day 13 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-uiux-ai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Test the new checkout.

## Run
```
python day-12/usability.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
