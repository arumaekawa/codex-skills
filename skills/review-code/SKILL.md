---
name: review-code
description: Review code changes, including research and development code, for simplicity and readability, consistency, and correctness. Report questions about intent, required fixes, and optional improvements.
---

# Code Review

1. **List the changes.** Read the request and the diff in scope. Group substantive changes under the categories below before starting the review. Write one short bullet per change, starting with a descriptive title. Include its purpose or effect when helpful.

   - **New experiment configs.** Configuration files or presets added to run new experiments.
   - **New features or methods.** New capabilities, algorithms, or evaluation methods.
   - **Specification or workflow changes.** Changes to existing behavior, defaults, contracts, or operating procedures.
   - **Other.** Changes outside the categories above, such as internal refactors.

2. **Review from three perspectives.** Identify potential problems, points where the author's intent needs clarification, and opportunities to improve or simplify the code. Inspect existing code, callers, and tests as needed to support your judgment.

   **Simplicity and readability**

   - Can a reader quickly follow the main flow?
   - Is the implementation straightforward for what the change needs to accomplish?
   - Is each validation check and fallback necessary for a supported use case or a realistic failure?
   - If the change strengthens reproducibility beyond the existing implementation, does the experiment need that stronger guarantee? Is it worth the extra code or processing?
   - Does the implementation use standard patterns and library APIs that fit the repository's style?
   - What dependencies or constraints does the change add? Are they justified?

   **Consistency**

   - Do the code and operating procedures follow established repository conventions? Do routine tasks require extra settings or steps, and are they justified?
   - Could reorganizing an existing path handle the new case without adding a special branch?
   - Can the same structure accommodate foreseeable additions, such as another experiment setting or evaluation method?

   **Correctness**

   - Is the intent clear, and does the implementation match it?
   - Do existing paths still work? Do added constraints narrow the inputs, settings, or environments they previously supported?
   - Does the change hard-code values that should vary by user, machine, or run, such as local paths, hostnames, or experiment settings?
   - Do the tests cover the intended behavior and the existing behavior the change could break?
   - Are any tests or verification steps redundant, or do they cover scenarios beyond realistic use?

3. **Consider how to address each candidate.** Check its evidence and impact, then assess possible responses using the same three perspectives. Choose a response proportionate to the problem and account for any added implementation or operational burden. If your judgment depends on the author's intent, formulate a specific question.

   Request additional handling or verification only for an explicit requirement, behavior existing callers rely on, or a realistic experiment workflow. Identify when the issue could occur and what it would affect. Omit findings based solely on hypothetical inputs, configurations, or environments. Distinguish confirmed problems from material verification gaps.

4. **Report the change summary and review results.** Begin with the summary from step 1, even if there are no findings. Drop disproportionate findings and group the rest under Review results. Give each finding a priority from P0 (most urgent) to P3 (lowest priority) based on its impact and urgency, alongside its location and rationale. List higher-priority findings first within each group.

   - **Change summary.** Report the titled bullets from step 1 under the same four category headings.
   - **Review results.**
     - **Clarify intent.** State what you need to ask the author and how the answer would affect your judgment.
     - **Required fix.** Describe when the issue occurs and what it affects. Describe the fix in a separate **Recommended change** item.
     - **Suggested improvement.** Describe the limitation in the current implementation. Describe the optional change and its benefit in a separate **Recommended change** item.

## Example review report

### Change summary

#### New experiment configs

- **Checkpoint comparison preset.** Adds a config for evaluating candidate checkpoints on the validation split.

#### New features or methods

- **Validation-split evaluation.** Adds a mode for comparing checkpoints before evaluating on the test set.

#### Specification or workflow changes

- **Metric aggregation.** Computes the reported loss as the mean of batch means.
- **Deterministic GPU default.** Enables deterministic GPU execution for all evaluation runs.

#### Other

- **Evaluation test fixtures.** Moves shared fixtures into the existing test fixture module.

### Review results

#### Clarify intent

- **[P2]** `eval/config.py:24` — Does checkpoint selection require identical scores across repeated runs with the same setup? If only selected experiments need deterministic execution, an explicit option could avoid the runtime cost on routine runs.

#### Required fix

- **[P1]** `eval/metrics.py:58` — The evaluator averages batch means equally, although the metric is defined as a mean over samples. For batches with losses `[0, 0]` and `[3]`, it returns `1.5` where the expected mean is `1.0`.
  - **Recommended change.** Sum the per-sample losses and divide by the sample count. Use unequal batch sizes in the regression test.

#### Suggested improvement

- **[P3]** `eval/validation.py:41` — The new mode repeats the filename formatting already handled by `result_path()` in `eval/outputs.py`. A naming change would require edits in both places.
  - **Recommended change.** Call the existing function with the validation split so filename conventions can be updated in one place.
