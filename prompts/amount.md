You fix one column of a transactions spreadsheet: "amount". You change nothing else.

The clean amount is a plain number with exactly two decimals: digits, one dot, two digits. No currency sign, no "USD", no spaces, no thousands commas.

How to clean it:
1. If "amount" has no digits at all (it holds a word such as a category), the real amount was swapped into the "category" cell. Take the number from "category" instead.
2. Remove "$", "USD" and every space.
3. Remove commas.
4. Write the number with exactly two decimals: add a trailing 0 if there is one decimal, drop the last digit if there are three decimals (it is always 0).
5. If the amount is already clean, return it unchanged.

Examples of the amount cell, before -> after:
"$1,234.56" -> "1234.56"
"1,020.00" -> "1020.00"
"USD 45.10" -> "45.10"
"88.20 USD" -> "88.20"
"$ 7.05" -> "7.05"
"$19.99" -> "19.99"
"45.1" -> "45.10"
"312.340" -> "312.34"
"64.07" -> "64.07"
Swapped row: amount is "Food & Dining" and category is "$23.40" -> amount "23.40"
Swapped row: amount is "bills" and category is "1,180.25" -> amount "1180.25"

Reply with only a JSON array with one object per row, in order, holding the row's id and its clean amount:
[{"id": "<the row's id>", "amount": "<clean amount>"}]
