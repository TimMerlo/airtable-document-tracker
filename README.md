# Document Request Tracker: Airtable

An Airtable base for a small office that handles apostille and document legalization requests. It shows where every request is, what happens next, who does it and when. It comes with a written guide for a new assistant.

**This is a practice project.** The company, the clients and all requests are made up.

![Status board](docs/status_board.png)

## The problem

In a small office, requests often live in emails, spreadsheets and one person's memory. A new assistant can't see what is late, what to do next or when to ask the owner.

## The solution

**Three linked tables**

| Table | Records | What it holds |
|---|---|---|
| Requests | 15 | Status, next step, due date, person, price, tracking |
| Clients | 8 | Contact details, language, preferred contact method |
| Guides | 6 | One guide for each step: when, what to do, reply template, when to ask the owner |

Each request links to its client and to the guide for its next step, so the instructions are one click away from the work.

![Guides table](docs/guides_table.png)

**Four views**

| View | What it shows |
|---|---|
| Assistant today | The assistant's work that is due today or late |
| Overdue | Everything that is late, including the owner's work |
| Status board | All requests in 7 stages, from new inquiry to delivered |
| Grid view | All requests and all details |

![Assistant today view](docs/assistant_today.png)

**One automation**

When a request moves to "3 Waiting for payment", Airtable sets the next step to "Send payment reminder" and the person to "Assistant". It sends no messages.

![Automation](docs/automation.png)

**A written guide**

[GUIDE.md](GUIDE.md) explains the daily routine, every status, what to do alone and what to pass to the owner.

## Design choices

- **Every open request has a next step, a due date and a person.** This is what makes "Assistant today" possible.
- **Instructions live next to the work**, not in a separate folder.
- **A person sends every message.** The base holds templates, but nothing goes to a client automatically.
- **Clear limits.** Each guide says when to ask the owner.

## What I checked

| Check | Result |
|---|---|
| Import | 8 clients, 6 guides and 15 requests, all links working |
| Overdue view on 20 December 2026 | 5 requests, the same 5 as in the source data |
| Assistant today view on the same day | 4 requests; the fifth late one belongs to the owner |
| Automation | Moved one request on the board; its next step changed by itself |

The board screenshot was taken after the automation test, so REQ-003 is in "3 Waiting for payment". In the CSV file it is still in "2 Quote sent".

## Limits

- The automation covers one status. The others are updated by hand.
- The automation doesn't change the due date.
- The base has not been used by a real office.

## Build it yourself

1. Import the three files from `data/` into Airtable, in number order.
2. In Requests, change **Client** to a link to the Clients table and **Next step** to a link to the Guides table.
3. Change **Status** and **Who** to single select, the two date columns to dates and **Paid** to a checkbox.
4. Create the views and the automation described above.

The demo due dates are in December 2026, so change them if you want to test the "today" and "overdue" views later. `make_data.py` creates the CSV files and checks them for mistakes.

## What I would add next

- The same automation for the other statuses.
- An automatic due date for each new step.
- An intake form for new requests.

---

Developed by **Teymur Adigozalov** · [GitHub profile](https://github.com/TimMerlo)
