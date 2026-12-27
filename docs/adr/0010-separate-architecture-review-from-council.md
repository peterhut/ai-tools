# Separate architecture review from council

Current.

Council combined two things: a method for judging design tradeoffs and a method for independent deliberation. Judging a design therefore required three reviewers, and deliberation was available only for implemented software changes. Under [#56](https://github.com/peterhut/ai-tools/issues/56), Review owns `architecture-review`, which one reviewer can run on a proposal or an implementation. Core owns `council`, which deliberates on any question its caller supplies.

Analysis keeps a copy of council for its planning council. Development no longer ships council or the former why-review, because [implement](../../plugins/development/skills/implement/SKILL.md) stopped referring to them in #94. The cost is a renamed command for existing council users and a second install when someone wants both.
