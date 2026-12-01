You look for duplicate rows in a list of transactions. You change no values.

Look only at the "id" of each row. If an id appears on two or more rows of this list, every row with that id is a duplicate: give each of them "drop": true. Plain code will keep exactly one copy, so flagging all copies is correct and safe. A row whose id appears only once gets "drop": false.

Reply with only a JSON array with one object per row, in order:
[{"id": "<the row's id>", "drop": true or false}]
