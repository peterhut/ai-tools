# Choosing slices

Keep one stream when the change fits a fresh context and can be verified together.
Otherwise size each slice for a fresh agent to understand, implement and check.
State what it contributes to the outcome, how to verify it and which results
must already exist. A preferred order alone creates no dependency.

- Prefer vertical slices that deliver one observable behaviour through the
  necessary layers. When integration is uncertain, start with a tracer bullet,
  the thinnest working path that tests the risky connection.
- Separate a preparatory refactor when it makes the next change safer or
  easier to review. Verify existing behaviour before building on it.
- For a widespread incompatible change, expand the interface to support both
  forms, migrate consumers in verifiable batches, then remove the old form
  after checking every consumer has moved. For compatible mechanical edits,
  batch directly by package or other independently checkable boundary.
  If batches cannot pass alone, identify the combined check on the integration
  branch and keep that outcome unverified until it passes.

Reuse the conversation or existing tickets. Share a short local plan if separate
contexts need it. Create tracker items only when useful and authorized.
