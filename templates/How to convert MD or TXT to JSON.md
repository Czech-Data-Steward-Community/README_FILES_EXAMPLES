## Generate All Formats Locally

If you prefer to work locally on your own computer—or want to fill out only one template (either .md or .txt) and generate the remaining formats automatically—you can use the converter script provided in this repository.

### Requirements
* **Python 3.7 or newer** (uses only built-in Python standard libraries; no extra packages required).

### Step-by-Step Instructions

1. **Download the files** into your local dataset folder:
   * One text template to fill in: either [`_README-MD.md`](_README-MD.md) (Markdown) **or** [`_README-TXT.txt`](_README-TXT.txt) (Plain text).
   * The converter script: [`converter_2json.py`](converter_2json.py).

2. **Fill in your README:**
   * Open `_README-MD.md` or `_README-TXT.txt` in any text editor.
   * Replace the `[bracketed examples]` with your dataset information and delete any sections that do not apply to your dataset.
   * *(Optional)* You can leave the top guidelines, license header, and `>` instruction comments in place, because the converter_2json script removes them automatically.

3. **Run the converter in your terminal:**
   * If you have specific names for your readmes, do not forget to change the titles in the bash commands. 
   Open a terminal or command prompt inside the folder containing your files and run:

   ```bash
   # If you filled out the Markdown template:
   python converter_2json.py _README-MD.md

   # Or if you filled out the Plain Text template:
   python converter_2json.py _README-TXT.txt

