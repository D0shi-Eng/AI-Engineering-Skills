---
name: vacuous-test-detection
description: "Finds and fixes tests that pass without checking anything: unawaited assertions, assertions that never run, tests of a mock instead of the code, and suites that collected zero tests. Use when upgrading a test library, reviewing generated or AI-written tests, a test still passes after the code is broken or deleted, a bug shipped despite green tests, or asked whether tests really test something. Keywords: false green, test always passes, unawaited promise, floating promise, mutation testing, no assertions, fast-check, flaky confidence."
---

# Vacuous Test Detection

A green test is evidence only if it can turn red. Prove that it can.

## Workflow

1. Confirm that the tests ran: read the count of collected, skipped and executed tests, not only the exit code.
2. Look for the patterns in the table below in the changed or suspicious tests.
3. Fix the cause in the test. After a library upgrade, compare the old and new type signatures: a function that now returns a promise must be awaited everywhere.
4. Search the whole repository for the same pattern and list every call site.
5. **Prove it red.** Break the code under test, or the expected value, in one place. Run the test, record the failure, then restore the file and confirm the diff is clean.
6. Prevent the return: enable the lint rule that catches it, such as `@typescript-eslint/no-floating-promises`, or require assertions (`expect.hasAssertions()`).
7. For critical code, run a mutation tool on those files (Stryker, cargo-mutants, mutmut) and read the survivors.

| Pattern | Why it passes | Fix |
|---|---|---|
| `fc.assert(...)` or `expect(p).resolves` without `await` | The test ends before the promise rejects | `await` it or return it |
| `expect` inside a callback, loop or `catch` that never runs | No assertion executes | Assert the count, or `expect.hasAssertions()` |
| `try { act() } catch (e) { expect(e)... }` | Passes when nothing is thrown | `expect(act).toThrow(...)` |
| Assertion on a mock's own return value | Tests the mock | Assert the output or state of the real unit |
| Expected value computed by the code under test | Both sides are wrong together | Use a literal or an independent oracle |
| Glob or filter matches no file | Zero tests, exit code 0 | Fail on empty; check the count |

## Example

fast-check 5 made `assert` asynchronous. Fixing only the import gives a green test that checks nothing:

```ts
import * as fc from 'fast-check';

it('parses every major', async () => {
  await fc.assert( // without await, a failing property does not fail this test
    fc.property(fc.integer({ min: 0, max: 10_000 }), (major) => {
      expect(parseMajor(`${major}.1.0`)).toBe(major);
    }),
  );
});
```

Proof that it can fail:

```bash
sed -i 's/toBe(major)/toBe(major + 1)/' parse.test.ts
npx vitest run parse.test.ts   # must report: Property failed after 1 tests
git checkout -- parse.test.ts  # only if the file had no other uncommitted changes
```

## Verification

- Each fixed test was seen failing for the intended reason, then passing after the restore.
- The number of executed tests did not drop.
- A repository-wide search shows no remaining call site of the same pattern.
- Report each check as PASS / FAIL / NOT_RUN with its evidence; never claim a result that was not observed.

## Pitfalls

- Treating a high coverage figure as proof. Coverage counts executed lines, not checked results.
- Leaving the deliberate break in the code.
- Deleting or loosening a test that turns red once it finally runs. That failure is a finding.

## Ground rules

- Do not change production behaviour while repairing tests, except for the temporary break in step 5.
- Quote the failing and the passing run as evidence.

## Output

The vacuous tests found with their pattern, the fix, the recorded red run for each, and the lint rule or check that prevents a repeat.
