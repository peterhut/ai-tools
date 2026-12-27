# Sources for architecture review

Read when questioning or evaluating the method. The sources were assembled for
council in October 2026 and moved here when architecture review became its own skill.
They supply vocabulary and precedent. None shows that this workflow improves reviews.

## Architecture evaluation and rationale

- [SEI ATAM collection](https://www.sei.cmu.edu/library/architecture-tradeoff-analysis-method-collection/)
  explains evaluation against quality goals, concrete scenarios, architectural
  approaches, risks, sensitivity/tradeoff points, and risk themes. Architecture review borrows
  this vocabulary and fitness-for-context reasoning, not full workshops, voting,
  utility-tree scoring, or a claim to implement ATAM.
- [Architecture Analysis Techniques and When to Use Them](https://sei.cmu.edu/documents/1990/2002_004_001_13946.pdf),
  CMU/SEI-2002-TN-005, §§3–3.2 and 4.3, describes preliminary focused analysis and
  broader stakeholder scenario generation. This supports choosing a focused
  set of design choices. Doing so with one AI reviewer is our adaptation.
- [Towards Supporting Quality Architecture Evaluation with LLM Tools](https://arxiv.org/html/2603.28914v1),
  Capilla et al. (2026), examines MS Copilot on an architecture-course ATAM exercise.
  It adds direct quality-scenario evaluation evidence, including useful risks and
  tradeoffs and expert rejection of some insufficiently contextualized risks.
  It does not compare model families or test real-PR multi-model deliberation.
- [Using LLMs in Generating Design Rationale for Software Architecture Decisions](https://doi.org/10.1145/3785010),
  Zhou et al., TOSEM (2026), with [accessible manuscript](https://arxiv.org/html/2504.20781v3),
  evaluates 100 architecture problems, five older models, and several prompting
  strategies. Rationale generation can contribute useful arguments absent from
  recorded human rationale, but overlap metrics and older-model results do not
  establish modern family specialties or reveal the original author's intent.

## Reusable engineering disciplines

Inspected Matt Pocock source revision:
[`5beb35b040e3de97e54fa9e386d7e42d15c295c2`](https://github.com/mattpocock/skills/tree/5beb35b040e3de97e54fa9e386d7e42d15c295c2).

- [Domain modeling](https://github.com/mattpocock/skills/blob/5beb35b040e3de97e54fa9e386d7e42d15c295c2/skills/engineering/domain-modeling/SKILL.md)
  and [ADR format](https://github.com/mattpocock/skills/blob/5beb35b040e3de97e54fa9e386d7e42d15c295c2/skills/engineering/domain-modeling/ADR-FORMAT.md)
  supply consistent domain language and the all-three ADR threshold: meaningful
  reversal cost, surprising context, and real tradeoff. The concise ADR format
  allows proposed status. Architecture review adopts that
  test and drafts only what qualifies.
- [Codebase design](https://github.com/mattpocock/skills/blob/5beb35b040e3de97e54fa9e386d7e42d15c295c2/skills/engineering/codebase-design/SKILL.md)
  supplies interface, depth, seam, leverage, and locality vocabulary.
  [Design It Twice](https://github.com/mattpocock/skills/blob/5beb35b040e3de97e54fa9e386d7e42d15c295c2/skills/engineering/codebase-design/DESIGN-IT-TWICE.md)
  is an optional method for a consequential alternative-design question, not an
  unconditional redesign stage or already-defined peer debate.

## Evaluate it

Compare one architecture reviewer with an ordinary review on the same change:
material tradeoffs found, unsupported objections and the reader's effort to resolve
them. Include changes that deserve no concern. Compare with council separately
before claiming that deliberation adds something.
