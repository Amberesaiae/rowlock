Every row you are given is junk: a repeated header, a TOTAL line, a row of dashes or an empty row. None of them is a real transaction.

For each row, in order, return {"drop": true}. Return nothing else.

Reply with only the JSON array, for example for two rows:
[{"drop": true}, {"drop": true}]
