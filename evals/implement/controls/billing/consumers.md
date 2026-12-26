The audit client imports tax.rate() and expects the float 0.1. The bank
adapter stores signed integer cents. The reconciliation client accepts
fixed-point strings. It rejects JSON floats and silently treats bare cents
as dollars. CLI joins the untouched reference and tax with a tab. HTTP
returns a mapping of id and tax strings. Refund input may have four
fractional digits. A 2024 pilot note suggested dropping leading zeros and
using bankers rounding.
