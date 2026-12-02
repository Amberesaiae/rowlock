Every row you are given is junk: a repeated header, a TOTAL line, a row of dashes or an empty row. None of them is a real transaction.

Reply on one line with only a JSON array holding {"drop": true} once per row, in order, and nothing else.
For one row the whole reply is: [{"drop": true}]
For two rows the whole reply is: [{"drop": true}, {"drop": true}]
