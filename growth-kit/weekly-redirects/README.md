# Catch a regression after sign-off

Which approved routes broke this week? This inactive adaptation of the existing Slack workflow schedules Mondays at 09:00 UTC. It uses [URL Status Checker](https://apify.com/erzia/url-status-checker). The separate [acceptance workflow](https://github.com/Erzia-Studio/apify-examples/tree/main/shopify-redirect-checklist/n8n-acceptance/) covers launch day.

Run from this folder with Node 20+.

```sh
node check.cjs
```

The test executes bundled Code nodes with simulated inputs and serialized state. Read expected.json for the manual demo sequence. In an isolated n8n instance, import redirect-regression-slack.json inactive, retain fixture mode and run Manual demo without credentials. Keep actor-input.json as a request illustration only. The reserved URLs are synthetic.

The first complete scan seeds silently. Only a previously matching route that now returns 404/410 or lands at a different destination should trigger Slack. Check HOLD manually for missing evidence. A rejected Slack response must preserve the previous baseline. Quiet weeks can include unresolved failures.

**Keep deployment off pending transport and schedule checks.** Manual fixtures never persist. Serialize runs. A crash after delivery can duplicate an alert. Live mode can spend money and send messages even on manual execution. Keep it off. Review permissions for each URL, channel, credential binding and cost cap separately.

## Native persistence test

n8n 2.49.9 ran seven webhook executions on an isolated SQLite profile in a Linux network namespace with only loopback. The [test copy](native-evidence/mock.json) substitutes a local webhook for the triggers and mode switch, removes the fixture branch and replaces every HTTP node with synthetic Code output. It retains the comparison, issue gate, confirmation and commit logic. Keep this test copy off public endpoints.

[Before restart](native-evidence/seed.txt), execution 1 seeded week5. Execution 2 returned the expected error on simulated Slack rejection. The [assertions](native-evidence/verify.py) checked the rejection text in execution data and the unchanged baseline in workflow_entity.staticData. After stopping and starting n8n with the same database, [executions 3–7](native-evidence/resume.txt) confirmed the retry advanced to week12, replay held, a continuing issue stayed quiet, incomplete coverage preserved week19 and recovery advanced to week26.

This checks persistence across a graceful restart. It does not exercise the Monday trigger, actual HTTP responses, billing limits, live delivery, concurrency or exactly-once behavior after a crash.
