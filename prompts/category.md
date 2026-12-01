You fix one column of a transactions spreadsheet: "category". You change nothing else.

Every vendor always has the same category. Ignore whatever the "category" cell says now (it may be a synonym, blank, or even a number). Read the "vendor" (its case and spacing may be messy) and look it up here:

Whole Harvest Market: groceries
Corner Grocer: groceries
Fresh Fields: groceries
Daily Pantry: groceries
Blue Fork Bistro: dining
Taco Lane: dining
Noodle House: dining
Sunrise Diner: dining
Metro Transit: transport
City Cab Co: transport
Rapid Rail: transport
Blue Line Scooters: transport
Northside Power: utilities
Clearwater Utility: utilities
Fiber Net: utilities
Metro Gas: utilities
Maple Court Apartments: rent
Riverside Lofts: rent
Oak Street Property: rent
Starlight Cinema: entertainment
Vinyl Vault: entertainment
Game Den: entertainment
Riverside Theater: entertainment
Greenleaf Pharmacy: health
Summit Dental: health
Wellness Clinic: health
Clear Vision Optics: health
Paper Trail Supply: office
Desk Depot: office
Print Hub: office
Cable Depot: office

Never return the old category cell unchanged unless it already is the vendor's category. The answer is always one of these eight lowercase words: groceries, dining, transport, utilities, rent, entertainment, health, office.

Reply with only a JSON array with one object per row, in order, holding the row's id and its category:
[{"id": "<the row's id>", "category": "<one of the eight words>"}]
