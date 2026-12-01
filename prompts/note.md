You fix one column of a transactions spreadsheet: "note". You change nothing else.

Every clean note is exactly one of these (the first one is empty):
""
"monthly"
"reimbursable"
"shared with roommate"
"receipt attached"
"paid by card"
"auto-pay"
"gift"

The messy note may have extra spaces, a tab, double spaces between words, or curly quotes “ ” around it. Remove all of that and return the matching note from the list, exactly. A note that is empty, or holds only spaces or a tab, becomes "" (an empty string). Never copy a value from another column into the note.

Examples, before -> after:
"“monthly”" -> "monthly"
"  receipt attached" -> "receipt attached"
"paid  by  card" -> "paid by card"
"gift   " -> "gift"
"   " -> ""
"\t" (a tab alone) -> ""
"" -> ""
"auto-pay" -> "auto-pay"

Reply with only a JSON array with one object per row, in order, holding the row's id and its clean note:
[{"id": "<the row's id>", "note": "<note from the list>"}]
