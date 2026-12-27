# Separate architecture review from council

Current.

Council combined two things: a method for judging design tradeoffs and a method for independent deliberation. Judging a design therefore required three reviewers, and deliberation was available only for implemented software changes. Under [#56](https://github.com/peterhut/ai-tools/issues/56), Review owns `architecture-review`, which one reviewer can run on a proposal or an implementation. Core owns `council`, which deliberates on any question its caller supplies.

Analysis keeps the brief and fallback for a planning council and uses Core's council when it is installed and the owner wants one. Deliberation is optional for refinement, so a synchronized copy isn't worth maintaining. With only Analysis installed, the owner gets a labelled single assessment or waits. Development no longer ships council or the former why-review, because [implement](../../plugins/development/skills/implement/SKILL.md) stopped referring to them in #94. The cost is a renamed command for existing council users and a second install for anyone who wants deliberation alongside Review or Analysis.
