![Saad · Python backends and AI evaluation · Diagram of a webhook retry after a worker crash](./route.svg)

I’m Saad. I work on **backend systems and AI evaluation** with Python, PostgreSQL and TypeScript. I’m interested in early-stage teams where I can follow a feature from the checkout screen down to the database.

**[Explore my portfolio ↗](https://saadtsx.github.io/)** · Replay a worker crash, inspect failed evaluations or try the support classifier in your browser.

| Project | Question I tested | Evidence |
| --- | --- | --- |
| [Ajeeb](https://github.com/saadtsx/ajeeb-platform) | Can a slow refresh move a delivered order backwards? | [PostgreSQL replay](https://github.com/saadtsx/ajeeb-platform/blob/main/apps/web/docs/order-replay.json) |
| [ParcelQueue](https://github.com/saadtsx/ParcelQueue) | Can a worker die after delivery without creating a duplicate receipt? | [Crash trace](https://saadtsx.github.io/ParcelQueue/) |
| [Checklane](https://github.com/saadtsx/Checklane) | Should four fixes be enough to ship? | [Release decision](https://saadtsx.github.io/Checklane/) |
| [TraceDesk](https://github.com/saadtsx/TraceDesk) | Can a correct citation still give a customer the wrong answer? | [Try a question](https://saadtsx.github.io/TraceDesk/) |

## Ajeeb · the order that went backwards

In [Ajeeb](https://github.com/saadtsx/ajeeb-platform), a customer could see “delivered” and then “out for delivery” because a slow refresh arrived after a live update. I reproduced the race and fixed the timestamp comparison, including two changes inside the same millisecond.

I disconnected a local PostgreSQL listener, missed 500 synthetic order updates, then reloaded the rows. All 500 orders kept their final status after a replay of duplicate and stale data.

[Regression tests](https://github.com/saadtsx/ajeeb-platform/blob/main/apps/web/lib/realtime/reconcile.test.ts) · [Replay code](https://github.com/saadtsx/ajeeb-platform/blob/main/apps/web/lib/realtime/orders.postgres.test.ts) · [CI run](https://github.com/saadtsx/ajeeb-platform/actions/runs/49266980987)

## The gap between delivery and acknowledgement

I wanted to know what [ParcelQueue](https://github.com/saadtsx/ParcelQueue) would do if a shop saved a shipment update and the worker died before it heard back. The replacement worker sent the update again. The shop recognised the event ID and kept **one receipt for two requests**.

In a local test with **10,000 synthetic shipments**, I repeated 100 submissions, injected rate limits and outages, and replayed 19 rejected events. Every accepted ID matched a receipt. The first row of the [event log](https://saadtsx.github.io/ParcelQueue/events.csv) is the crash.

[PostgreSQL lease logic](https://github.com/saadtsx/ParcelQueue/blob/main/store.py) · [Crash test](https://github.com/saadtsx/ParcelQueue/blob/main/bench.py) · [Linux CI run](https://github.com/saadtsx/ParcelQueue/actions/runs/49140184723)

## How a warranty question turned into a test suite

**[TraceDesk](https://github.com/saadtsx/TraceDesk)** uses a small scikit-learn classifier to look up product policies. Ask it *“What does the warranty exclude?”* and it can give you the length of the warranty. The source is real. The answer misses the question.

**[Checklane](https://github.com/saadtsx/Checklane)** grew out of that problem. It checks structured answers, citations and proposed tool calls across 240 synthetic cases. A rule change fixed four cases, but 27 of 120 still failed. [CI withheld the release bundle](https://github.com/saadtsx/Checklane/actions/runs/49129388786). The [paired report](https://saadtsx.github.io/Checklane/holdout/) shows what changed.

**Get in touch** · Mention [@saadtsx](https://github.com/saadtsx) in a GitHub discussion or issue.
