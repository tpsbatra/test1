# Shipment Summary

A small web page that runs a Python program in your browser. There is nothing to install.

## What the page does

- Reads the order data in `orders.csv`.
- Runs the program in `shipment_summary.py`.
- Shows the shipped revenue for each warehouse, how many orders were cancelled, which warehouse has the most pending orders, and the overall total.
- Lets you download the result as `summary.txt`.

The Python code runs inside the page using Pyodide, so your data never leaves your computer.

## How to open it

**On the web:** open the GitHub Pages link for this project. See `PUBLISHING.md` for how to set that up.

**On your own computer:** opening `index.html` by double-clicking it will not work, because browsers block pages that read files straight off the hard disk. Start a tiny local web server instead. Open a terminal in this folder and run:

```
python3 -m http.server 8000
```

Then visit `http://localhost:8000` in your browser. Press `Ctrl+C` in the terminal when you are finished.

## The five files

| File | What it is |
| --- | --- |
| `index.html` | The web page |
| `shipment_summary.py` | The Python program |
| `orders.csv` | The order data |
| `README.md` | These notes |
| `PUBLISHING.md` | How to publish the page on GitHub |

All five files must stay together in the same folder, with no subfolders.

## How to change the data

1. Open `orders.csv`. You can edit it on GitHub, or in any text editor, or in Excel.
2. Keep the first line exactly as it is. Those are the column names:

```
order_id,warehouse,item,quantity,unit_price,status
```

3. Add, change or remove the lines below it. Each line is one order, with the values in the same order as the column names.
4. `status` must be spelled `Shipped`, `Pending` or `Cancelled`, with a capital first letter.
5. `quantity` and `unit_price` must be plain numbers, with no commas and no currency symbol.
6. Warehouse names can be anything you like. The program picks them up from the file and sorts them alphabetically, so you can add a fourth warehouse without touching the code.
7. Save the file, then refresh the page and press **Run the summary** again.

If a page still shows the old numbers, do a hard refresh (`Ctrl+Shift+R`, or `Cmd+Shift+R` on a Mac).
