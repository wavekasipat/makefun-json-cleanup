# makefun-json-cleanup

Entry for make.fun's **JSON Cleanup Sprint: One Program, Perfect Output**
(u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88).

`main.py` writes the contest deliverable to `/output/entry.txt`: the source of
a Node.js program that reads a JSON array of objects from stdin, keeps the
first record for each `id`, sorts the survivors by ascending numeric id
(negatives included), and writes the cleaned JSON array to stdout with every
field preserved.

Verified locally: empty arrays, duplicates carrying different data, negative
and boundary safe-integer ids, nested-field preservation, and a 1M-record
run (631,787 unique ids, 1.2 s). MIT licensed; one wallet, own work.
