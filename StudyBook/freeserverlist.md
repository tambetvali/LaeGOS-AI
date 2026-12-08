# Hosting LaGOS-MCP: What Is Easy to Serve, and Which Free Hoster Fits

## What we serve in v0.1

The first version serves 3 main links, plus 2 special links, plus 2 additional links. Total 7 entry links.

It is one tool, named get_main_links, that returns the same JSON every time. No login, no database, no scraping, no long compute, no user state.

This is the definition of a small MCP service in our context.

## What is easy to serve: small MCP services

Small MCP services share these traits:

- Stateless: every call returns the same answer, no memory between calls
- Static or near static: answers come from a small fixed list, not from live fetching
- One or few tools: one clear job, not a whole platform
- Short responses: JSON with a few fields, not large files
- Low traffic: a few calls per day, not thousands per minute
- Short compute: milliseconds, not minutes
- No auth: no login, no per user data
- No database: no reads and writes to keep in sync

Our v0.1 fits all of these. That is why it is easy to serve.

Easy to serve means:

- It can sleep when idle. A cold start of 5 to 10 seconds is fine.
- It can run on 512 MB RAM or less.
- It can run on a free tier with no always on guarantee.
- It can be deployed as one file plus one requirements file.
- It can be tested locally and then copied to a host with no changes to logic.

## What is hard to serve: all MCP services

All MCP services in our context means the full LaGOS-MCP, not just v0.1.

That would include:

- Many tools: conversions for many number systems, document fetching, index search, category listing, flashcards generation
- Live fetching: reading sitemaps, code repos, studybook pages, and other sources that change
- User state: comments, work data, and history that must be stored and returned in the next call
- Long compute: calculus, conversions with many cases, and generation of many flashcards
- Larger responses: full document text, not just links
- Auth later: login plugins and a calculator in a separate implementation
- Higher traffic: many users calling at once

Hard to serve means:

- It cannot sleep without hurting users. A cold start breaks a conversation.
- It needs more RAM and CPU for compute and fetching.
- It needs a database for comments and work data.
- It needs persistent storage for indexes and registries.
- It needs monitoring for failed fetches and stale sources.
- It needs a paid tier or a truly always on free VM.

Free hosters can serve small MCP services well. They can serve all MCP services only with compromises, mainly sleep, timeouts, and small RAM.

## Free hosters compared

### Summary table

| Hoster | Free offer | Fit for small | Fit for all | Main limit | Ease |
| --- | --- | --- | --- | --- | --- |
| Render | 750 hours per month, spins down when idle | Very good | Medium | Cold start, 512 MB RAM | Very easy |
| Fly | 3 small shared VMs in free allowance | Very good | Good | Needs CLI and Dockerfile | Medium |
| Hugging Face Spaces | Free Space with 2 vCPU and 16 GB RAM | Good for demo | Medium | Sleeps after inactivity | Very easy |
| Koyeb | 1 small nano service free | Good | Medium | Small RAM, spins down on free tier | Easy |
| 【entity-Oracle¦canonical_name=Oracle】 Always Free | 1 always free VM, 1 CPU and 1 GB RAM | Very good | Good | More setup, you manage the VM | Harder |
| Cloud Run | Free tier for requests and compute time | Good | Medium | Cold start, serverless limits | Medium |
| Railway | Trial credit, not permanent free | Good for short test | Poor for long term free | Credit runs out | Easy |
| Vercel | Free serverless | Poor for MCP streaming | Poor | Timeouts, cold starts, no long lived connections | Easy for web, hard for MCP |

### Render

Best for: first deploy, fastest path from code repo to a remote URL.

How it works: connect your code repo, set the start command, deploy. It sleeps when idle.

For small: very good. The first call after sleep is slow, then it is fast.

For all: medium. Sleep and 512 MB RAM become limits when you add fetching, generation, and a database.

### Fly

Best for: always on free, more control.

How it works: you write a Dockerfile, deploy with CLI, you get small shared VMs in the free allowance.

For small: very good. It can stay always on, so no cold start.

For all: good. More control over RAM, CPU, and storage than serverless, but you still need to manage it.

### Hugging Face Spaces

Best for: demo and sharing.

How it works: you push code and a Dockerfile, you get a public Space.

For small: good. Very easy to share a demo.

For all: medium. It sleeps, and it is made for demos, not for a production MCP server.

### Koyeb

Best for: simple deploy from repo, with less setup than a VM.

How it works: connect your code repo, set the start command, deploy.

For small: good. Simple and fast.

For all: medium. Small RAM and sleep on the free tier limit larger services.

### 【entity-Oracle¦canonical_name=Oracle】 Always Free

Best for: truly always on, no sleep, without paying.

How it works: you get one always free VM. You install Python, copy the code, and run it as a service.

For small: very good. No sleep, fast first call.

For all: good. You control the VM, so you can add a database and storage. The cost is your time to set it up and keep it updated.

### Cloud Run

Best for: container based HTTP, with pay per use.

How it works: you build a container, deploy it, it scales to zero when idle and scales up on request.

For small: good. Easy to deploy a container.

For all: medium. Cold starts and serverless limits make long compute and persistent connections harder.

### Railway

Best for: short test, not long term free.

How it works: you get trial credit, deploy from repo, it is very easy.

For small: good for a short test.

For all: poor for long term free, because the credit runs out and there is no permanent free tier.

### Vercel

Best for: web sites, not for MCP servers.

How it works: serverless functions for web requests.

For small: poor for MCP streaming. It can serve a static JSON, but not a long lived MCP connection.

For all: poor. Timeouts and cold starts break MCP streaming and long compute.

## How to run it yourself

Local, for testing:

    python lagos_mcp.py

Remote, for sharing:

    python lagos_mcp_http.py

In both cases, call the tool named get_main_links. The tool must return the same JSON every time.

## Recommendation

Start with Render for v0.1. It is the fastest path to a remote URL, and sleep is fine for a small static tool.

Move to Fly or Oracle Always Free when you need no sleep, or when you add fetching, generation, and a database for the full service.

Do not start with serverless for MCP. Start with a small always on or sleep tolerant host, then grow.
