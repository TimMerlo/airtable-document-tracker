# Document Request Tracker: Assistant Guide

*Practice project. The company, clients and requests are made up.*

**Who this is for:** a new assistant, from day one.
**Guide owner:** the business owner. **Last checked:** 20 December 2026.

## 1. Where things are

| Table | What you find there |
|---|---|
| **Requests** | One row for each document request: status, next step, due date, price |
| **Clients** | Contact details, language and how the client prefers to be contacted |
| **Guides** | What to do at each step, with a reply template |

| View (in Requests) | Use it to |
|---|---|
| **Assistant today** | See your work that is due today or late |
| **Overdue** | See everything that is late, including the owner's work |
| **Status board** | See where every request is |
| **Grid view** | See all requests and all details |

## 2. Your daily routine

1. Open **Assistant today** and start with the oldest due date.
2. Open the request and read its **Next step**.
3. Click the next step to open its guide. Follow **What to do**.
4. Copy the **Reply template**. Replace every word in { } before you send it.
5. Update the request: **Status**, **Next step**, **Next step due** and **Who**.
6. At the end of the day, check **Overdue**. Tell the owner about anything that is still late.

**A request is up to date when** its status is correct and it has a next step, a due date and a person. Delivered requests don't need these.

## 3. What each status means

| Status | Next step | Who |
|---|---|---|
| 1 New inquiry | Send quote | Assistant |
| 2 Quote sent | Follow up on quote | Assistant |
| 3 Waiting for payment | Send payment reminder | Assistant |
| 4 Waiting for documents | Ask client for originals | Assistant |
| 5 In progress | Check status with the authority | Owner |
| 6 Shipped | Confirm delivery with client | Assistant |
| 7 Delivered | None | None |

## 4. What Airtable does for you

When a request moves to **3 Waiting for payment**, Airtable sets the next step to "Send payment reminder" and Who to "Assistant".

You still set the **due date** yourself. For all other statuses, update every field by hand.

*For the owner: the automation is called "Payment status sets next step". It finds the guide by name, so if you rename "Send payment reminder", change the automation too.*

## 5. When to ask the owner

| Do it yourself | Ask first | Always pass to the owner |
|---|---|---|
| Quotes with a listed price | A new destination, or a price that isn't listed | Refunds and payment problems |
| Follow-ups and reminders | Any discount | Lost or damaged documents (same day) |
| Asking for originals | | Contact with the authority |
| Confirming delivery | | Tracking that hasn't moved for 3 days |

## 6. Client information

- Don't copy client details or documents outside the company's systems.
- Check the client's name and email address before you send anything.
- Use made-up examples for training, never real client files.

## 7. If something looks wrong

| Problem | What to check |
|---|---|
| A request isn't in **Assistant today** | Is **Who** set to Assistant? Is the due date today or earlier? |
| The next step didn't change | Is the status exactly "3 Waiting for payment"? Wait a few seconds, then change it by hand and tell the owner |
| You changed something by mistake | Press Cmd+Z (Mac) or Ctrl+Z (Windows) straight away |
