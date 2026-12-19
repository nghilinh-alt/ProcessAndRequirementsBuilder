**From:** Rachel Tan, CEO, BookFlow Australia
**To:** Consultant
**Subject:** Why we keep shipping the wrong things

Hi,

Some background before our session next week.

BookFlow is a Brisbane software company of about 35 people. Our product is a subscription booking app for small businesses such as hairdressers, beauty salons and fitness studios. Their customers use it to make and cancel appointments, get reminders and pay deposits, and the business owners use it to manage availability, bookings and customers.

We are growing, but the way we decide what to build and get it out the door has not kept up. Feature requests arrive by email, through support tickets in Zendesk and in Slack, and nobody has the full list. Developers sometimes start work before anything has been approved. Sales promises features to prospects without talking to product. Priorities change in the middle of a sprint. Testing depends on who is around, and two of our last five releases broke something customers noticed. I can't get a straight answer on what is in the next release.

What I want is simple: we build the right features, and we ship them predictably and safely. Please read the notes below.

Rachel

---

**Product planning workshop: 3 December** (notes by Amir, Business Analyst)

Attendees: Rachel (CEO), Dana (Head of Product), Tom (Product Manager), Amir (BA), Kate (Development Lead), Leo (QA Tester), Priya (Customer Support Manager), Ben (Sales Manager)

- Ideas come from customers, support, sales and the team. Dana wants one place to capture every feature request, with who asked for it and why. Jira is where the backlog lives, but half the requests never get there.
- Every request should be assessed by product before it goes on the backlog. Tom says he doesn't have time to assess them all.
- Every backlog item must have a priority. At the moment priorities live in Tom's head.
- Nothing should go into development until product has approved it and it has acceptance criteria. Kate says developers pick things up from Slack messages and "just start".
- Ben said sales needs to be able to commit to dates for big prospects. Dana said only product can commit to dates. (Not resolved.)
- Releases go out every two weeks. Dana wants a release plan that shows what is in each release and that management can see.
- Code is in GitHub and deployed with GitHub Actions. Designs are in Figma.
- Leo: every feature must pass its tests before release, but there is no agreed list of required tests. Releases go out even when Leo hasn't finished.
- No release can go out with an open critical defect. Last month one did.
- Anything that touches customer personal information must have a security review before release.
- Customer-facing screens must meet WCAG 2.1 AA accessibility.
- A production release needs approval from both the Head of Product and the Development Lead.
- Emergency fixes can skip the normal process, but only with the Development Lead's approval, and they must be reviewed within two working days.
- Every released feature should link back to the backlog item it came from, so we can see why we built it.
- Priya: once a feature is live, support hears what customers think, but that feedback never gets back to product.
- Kate asked whether we can move the team offsite to February. (Not for this project.)

---

**Comments collected by Priya (Support) and Kate (Development)**

> "A salon owner asked for a waitlist feature three times. I logged it in Zendesk each time. Nothing happened." — support agent

> "Sales told a gym chain we'd have class packs by March. First I've heard of it." — developer

> "We were halfway through the deposits work when it got bumped for something else." — developer

> "I found out about a release when customers started calling." — support agent

> "Priorities change mid-sprint, every sprint." — developer

> "I don't know what 'done' means for half the tickets." — QA tester
