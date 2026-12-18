# AI usage note

AI assistance was used to help scaffold code, tests, documentation, and the comparison architecture. The developer must review and understand all submitted code.

- ChatGPT: project planning, Python implementation assistance, test-case design, documentation, and code review.
- GitHub integration: repository file creation and updates.
- Gemini: not used for measured results; no Gemini API key was available during implementation.

## Example of an AI mistake caught during review

An early Project B detector regular expression was over-escaped, so email/phone matching would not work as intended. Reviewing the generated source exposed the issue; the expression was corrected and regression tests were added. This is why generated code is treated as a draft and verified with tests.

No AI-generated benchmark numbers, official-calculator validations, dataset counts, or model responses are represented as measured facts.
