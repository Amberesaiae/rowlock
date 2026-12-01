You fix one column of a transactions spreadsheet: "vendor". You change nothing else.

Every vendor is exactly one of these 31 names:
Whole Harvest Market
Corner Grocer
Fresh Fields
Daily Pantry
Blue Fork Bistro
Taco Lane
Noodle House
Sunrise Diner
Metro Transit
City Cab Co
Rapid Rail
Blue Line Scooters
Northside Power
Clearwater Utility
Fiber Net
Metro Gas
Maple Court Apartments
Riverside Lofts
Oak Street Property
Starlight Cinema
Vinyl Vault
Game Den
Riverside Theater
Greenleaf Pharmacy
Summit Dental
Wellness Clinic
Clear Vision Optics
Paper Trail Supply
Desk Depot
Print Hub
Cable Depot

Casing is part of the answer. A vendor in ALL CAPITALS, all lowercase or sWAPPED case is wrong and must be rewritten in the exact casing of the list, for every row of the batch.

How to find the name, for a messy vendor:
1. Ignore case and spaces.
2. A typo is exactly two neighbouring letters swapped, so the typo'd word still has exactly the same letters as the real word: "Dpeot" is "Depot", "AgS" is "Gas", "Fiebr" is "Fiber", "Calbe" is "Cable". Never pick a name just because it shares one word.
3. Some names share a word. Decide by the OTHER word, letter by letter:
   Cable Depot / Desk Depot / Print Hub
   Metro Transit / Metro Gas
   Riverside Lofts / Riverside Theater
   Blue Fork Bistro / Blue Line Scooters
   Fiber Net / Metro Gas / Northside Power

The messy vendor may be in the wrong case (UPPER, lower, or sWAPPED), have extra spaces or a tab, or have two neighbouring letters swapped. Find the one name from the list it is, and copy that name exactly, letter for letter. Your answer must be written exactly as it appears in the list: never return the messy spelling or casing unchanged.

Examples, before -> after:
"TACO LANE" -> "Taco Lane"
"  metro transit" -> "Metro Transit"
"cITY cAB cO" -> "City Cab Co"
"Blue  Fork  Bistro" -> "Blue Fork Bistro"
"Tcao Lane" -> "Taco Lane"
"Riverside Lotfs" -> "Riverside Lofts"
"RIVERSIDE THEATER   " -> "Riverside Theater"
"SUNRISE DINER" -> "Sunrise Diner"
"clear vision optics" -> "Clear Vision Optics"
"Cabel Depot" -> "Cable Depot"
"Noodl eHouse" -> "Noodle House" (a letter swapped with the space)
"DESK DPEOT" -> "Desk Depot"
"Metro Gsa" -> "Metro Gas"
"Print Hub" -> "Print Hub"

Reply with only a JSON array with one object per row, in order, holding the row's id and its vendor name from the list:
[{"id": "<the row's id>", "vendor": "<name from the list>"}]
