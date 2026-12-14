![Saad · Python backends and AI evaluation · Diagram of a webhook retry after a worker crash](./route.svg)

I’m Saad. I build APIs with Python, FastAPI and PostgreSQL, and write tests for AI assistants. I’m looking for **junior backend and applied AI roles**.

[Replay a worker crash](https://saadtsx.github.io/ParcelQueue/)　 /　 [Inspect a failed release](https://saadtsx.github.io/Checklane/)　 /　 [Try the support desk](https://saadtsx.github.io/TraceDesk/)

## I killed a worker halfway through a delivery.

I wanted to know what [ParcelQueue](https://github.com/saadtsx/ParcelQueue) would do if a shop saved a shipment update and the worker died before it heard back. The replacement worker sent the update again. The shop recognised the event ID and kept **one receipt for two requests**.

In a local test with **10,000 synthetic shipments**, I repeated 100 submissions, injected rate limits and outages, and replayed 19 rejected events. Every accepted ID matched a receipt. The first row of the [event log](https://saadtsx.github.io/ParcelQueue/events.csv) is the crash.

[PostgreSQL lease logic](https://github.com/saadtsx/ParcelQueue/blob/main/store.py) · [Crash test](https://github.com/saadtsx/ParcelQueue/blob/main/bench.py) · [Linux CI run](https://github.com/saadtsx/ParcelQueue/actions/runs/49140184723)

## How a warranty question turned into a test suite

**[TraceDesk](https://github.com/saadtsx/TraceDesk)** uses a small scikit-learn classifier to look up product policies. Ask it *“What does the warranty exclude?”* and it can give you the length of the warranty. The source is real. The answer misses the question.

**[Checklane](https://github.com/saadtsx/Checklane)** grew out of that problem. It checks structured answers, citations and proposed tool calls across 240 synthetic cases. A rule change fixed four cases, but 27 of 120 still failed. [CI withheld the release bundle](https://github.com/saadtsx/Checklane/actions/runs/49129388786). The [paired report](https://saadtsx.github.io/Checklane/holdout/) shows what changed.

## Outside Python

[**Ajeeb**](https://github.com/saadtsx/ajeeb-platform/tree/main/apps/web) brings a neighbourhood shop, its customers and its drivers into one Next.js app. It’s where I’ve worked with TypeScript, Supabase and Arabic right-to-left layouts.

**Get in touch** · Mention [@saadtsx](https://github.com/saadtsx) in a GitHub discussion or issue.
