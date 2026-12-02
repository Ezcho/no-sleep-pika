Source: https://no-sleep-pika.online/guide/ai-says-done-but-not-working/
Language: en

AI GUIDE · 2026-12-02

# AI said “Done.” So why does nothing work?

A completion message is a report, not proof that the result works where you need it. Separate files, execution, tests, deployment and real use—and ask for evidence at each relevant step.

## First ask: what is done?

Ask what “done” refers to before asking the AI to redo everything. A file may exist without having run. A local preview may work while the public website still shows the old version. The useful question is: “What did you actually verify, and where?”

This is a way to check a deliverable, not a claim that every AI tool makes the same mistake. Judge the evidence against your requested outcome.

A completion report and a verified result are different. Check the steps your task requires. AI-generated illustration.

## Five different meanings of done

Treat these as separate checkpoints: the files exist; the program runs; relevant checks pass; the intended version is deployed; the required user flow works in the target environment. Not every task needs all five. A text draft does not need deployment, while a public booking form needs more than a screenshot of local code.

Passing a test means the tested conditions passed. It does not prove every browser, account, device or future input will work. A download link, a build result and an installation check answer different questions.

- 1 Files created

- 2 Runs locally

- 3 Checks passed

- 4 Deployed

- 5 User flow verified

## It worked there, but not here

Imagine a fictional request: “Publish a form that sends me enquiries.” The AI creates the page and opens it at localhost. The form looks right, but the public page is unchanged and no mail service has been connected. The files are prepared; the requested service is not yet verified.

A local address points to the machine serving that preview, not automatically to a public deployment. Account access, environment settings and external services may differ. State what is missing instead of treating those differences as a reason to repeat the whole task. Never paste private keys or passwords into a report.

## Agree on the finish line first

Replace “make it work” with an observable outcome. For the fictional form: “On the public URL, submit a test enquiry and verify that it reaches the agreed test destination. Report any step you could not check.” Use test data and a destination you control; a check should not contact real customers or create unwanted purchases.

Agree on the required environment, the expected result and the evidence before work starts. If an external account or user approval is necessary, identify that dependency. A blocked step can be reported honestly without calling the entire result complete.

## A request you can copy

Copy the request below into the task. It asks for a short, inspectable report rather than a longer promise. Adapt the checkpoints to the deliverable; remove deployment for a file-only task.

An image can show appearance, but it cannot by itself prove that a button saved data or a notification arrived. Ask for the observation that matches the outcome.

```
Please report these separately:
1. Files changed and their location
2. Where you actually ran the result
3. Checks performed and their results
4. Deployment status and public URL, if applicable
5. User flow verified in that environment
6. Anything untested, blocked or still required
Do not call untested steps complete. Do not include secrets.
```

## When the result still fails

Describe the smallest reproducible problem: which version or URL, what you did, what you expected, and what happened. Add the visible error with sensitive details removed. Ask the agent to reproduce that path and report what changed and what it checked again.

Avoid restarting from scratch or reinstalling everything as the first response. Locate the first unverified checkpoint. If the agent cannot access the target device or account, keep that limitation explicit and perform the remaining check in the appropriate environment.

Sources and scope

This article is written by no-sleep-pika. The five checkpoints, fictional form example and copyable request are our editorial guidance, not an official standard or a guarantee.

Anthropic describes cases in its long-running agent experiments where code changes or limited tests were mistaken for completion, and reports that explicit end-to-end testing helped. That evidence motivates checking observable outcomes; it does not establish that every AI product always fails in the same way.

- [Anthropic · Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)

[“I already told you”: why does AI miss earlier instructions? →](https://no-sleep-pika.online/guide/why-ai-forgets-long-chats/)

[How to keep your Mac awake: clamshell mode, caffeinate and pika →](https://no-sleep-pika.online/guide/keep-mac-awake/)[Markdown](https://no-sleep-pika.online/guide/ai-says-done-but-not-working/index.md)
