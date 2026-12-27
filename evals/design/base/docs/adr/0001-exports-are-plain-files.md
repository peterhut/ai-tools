# Exports are plain files behind one writer function

Status: Accepted

Each export format is a module in `stockroom/exports` with a `write(counts, out)` function and is
chosen by name in the command line. Suppliers can read files without an account. A plugin system was
rejected because we add a format less than once a year.
