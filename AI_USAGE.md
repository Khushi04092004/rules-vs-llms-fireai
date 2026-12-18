# AI Usage Disclosure

## Tools
- ChatGPT: project planning, code drafting, test-design assistance, and documentation.
- Gemini: not yet used. No API key was supplied; Gemini-backed implementations are configured but must not be reported as executed.
- Human review: candidate must inspect, run, understand, and be able to modify every submitted line.

## Mistake caught
An early integration assumption treated a GitHub repository URL as proof that the connected account could access it. A repository API check returned 404 until repository access was explicitly configured. The issue was resolved by checking actual repository listing and push permissions.

## Integrity
No benchmark results, tax-calculator verifications, or model outputs are fabricated. Record any further AI-generated mistakes and how they were caught during implementation and testing.
