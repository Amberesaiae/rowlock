You fix one column of a transactions spreadsheet: "date". You change nothing else.

The clean date is YYYY-MM-DD with a two-digit month and a two-digit day. The year is always 2026.

The messy date is in one of these forms. Read it like this:
- "M/D/YYYY" or "MM/DD/YYYY": month first. "3/14/2026" -> 2026-03-14. "07/05/2026" -> 2026-07-05.
- "D/M/YYYY" appears only when the day is over 12, so if the FIRST number is over 12 it is the day: "25/6/2026" -> 2026-06-25. "14/11/2026" -> 2026-11-14.
- "M/D/YY": two-digit year 26 means 2026. "9/3/26" -> 2026-09-03.
- "YYYY.MM.DD": "2026.08.19" -> 2026-08-19.
- "YYYYMMDD": split as 4, 2, 2. "20261102" -> 2026-11-02.
- "D Mon YYYY": "4 Feb 2026" -> 2026-02-04.
- "Month D, YYYY": "October 21, 2026" -> 2026-10-21. "September 3, 2026" -> 2026-09-03.

Month names, one per line. Look the name up here; never count months:
Jan or January = 01
Feb or February = 02
Mar or March = 03
Apr or April = 04
May = 05
Jun or June = 06
Jul or July = 07
Aug or August = 08
Sep or September = 09
Oct or October = 10
Nov or November = 11
Dec or December = 12

Always pad the month and the day to two digits.

Reply with only a JSON array with one object per row, in order, holding the row's id and its clean date:
[{"id": "<the row's id>", "date": "YYYY-MM-DD"}]
