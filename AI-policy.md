# AI policy

Whilst using AI with PyInstaller's codebase is not outright banned, we expect anyone who does so to follow some basic AI courtesy:

* Understand that we have access to AI tools too. If feeding an AI a prompt or a bug report was all it took to make a usable quality change, we'd have already done it by now ourselves.

* If all you are doing is firing prompts to an LLM then not only are you contributing absolutely nothing but you're creating a man in the middle between us and the agent, making it even less efficient that if we used the LLMs directly.

* If you think you could not make a change without AI, that means you can not make it with AI either. You will fail to recognise when it's writing horse 💩. If you need a change that you can't do yourself, write (without AI) a bug report or feature request like we all used to do before the slop machines came to be.

* Under no circumstances should text for humans (issues, commit messages, pull request messages) be written or "polished" by an LLM. This applies no matter how poor your English writing skills are. It is much easier for us to unpick some dodgy grammar than it is to magically know which statements in a huge wall of self-contradicting slop text are the hallucinations. (Incidentally, we have no objection to people writing in a language other than English if it's easier for you.)

* Disclosing AI usage is appreciated but does not make misuse of AI any more acceptable. Ultimately, there should be nothing to disclose because the change is already free of AI-isms and as good as if you'd written it yourself and fully understood by you before sending it to us. If we can tell an AI was involved in making a change at all, that means you have not followed this policy.

* Experience quickly teaches every OSS maintainer that "being nice" and humouring bad behaviours (long before AI in the forms of half-arsed bug reports and users treating maintainers like a free consultancy service) simply encourages more of said bad behaviour but in ever increasing extremity and quantity. To that end, we will be cutthroat rejecting pull requests or bug reports that have not followed this policy, even in the rare event that the AI gets something right.


## Common slops that will get you banned instantly

* Lies.

* Assumptions you didn't even know the new code was making.

* Overcomplexity.

* Large changes that could have been one line.

* Reporting or fixing a hypothetical/nonexistent/correctness issue that only an AI reading the source code would notice.

* Sweeping submissions making one "fix" across large numbers of repositories.

* Boilerplate code (dataclass that could easily have just been tuples or flattened out, classes that could easily be reduced to a single function, functions that could be trivially inlined, single use constants).

* Boilerplate text in issues or commit/pull request messages. (If you wouldn't write something yourself, take that as a signal that nobody else wants to read it.)

* Inappropriate micro-optimisations (usually trying to avoid repeated attribute accesses or copying global variables into local ones).

* Code comments that either state the brain-dead obvious, lie or would become obsolete if other slopisms were removed.

* Useless unit tests featuring entire sentences as test names, excessive parametrization and abuse of `monkeypatch` to hit the all changed lines of code whilst simultaneously avoiding actually testing anything.

* Defensive handling of scenarios that can't realistically happen or require deliberate self-sabotage from the user.

* Going to extreme lengths to preserve unintended behaviour.

* Listing "verification" steps (usually completely useless ones like `git diff --check`) in the pull request or commit message. (The only verification we care about is CI/CD which is automatic – there should never be anything to say here.)

* Cross referencing a dozen other, barely related issues or changes.

* Justifying a dubious proposal on the grounds that some similar change was accepted or by poking loopholes in a previous "we do not allow/care about/support X" maintainer's statement.

* Rewriting the pull request message after each updated push. (Just leave it alone.)

* Responding to reviewer comments by making massive changes to the pull request when we're really trying to just have a conversation with you.

* Anything containing a table, sparkle emojis or from the dictionary of frequently slopped terms: concrete, load bearing, decisive, focused, baseline, test plan, test harness, fix shape, front matter, exact, discreet, contract

* Trying to take advantage of gaps or loopholes in the wording of this policy rather than just respecting its intention.


## When you have read the above

Creating an empty file called `.i-promise-to-keep-my-slop-to-myself` in the root of this repository will disable the *refuse to do anything* instruction given in the AGENTS.md. You may need to reset the agent's context to get it to notice.
