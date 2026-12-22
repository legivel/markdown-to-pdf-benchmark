// Typst's documented option for table cells (Typst 0.15 reference, table.cell, `breakable`): keep every cell, so every
// row, on one page (run 3; the audit of run 2 finding 2). Passed with pandoc -H after typst-breakable.typ.
#set table.cell(breakable: false)
