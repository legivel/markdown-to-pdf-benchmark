<!-- part:front -->
# Ardleigh Grid operations handbook, March 2026

This handbook collects the documents that the operations, billing, metering and customer teams of Ardleigh Grid used in March 2026: the monthly report, a customer statement, the procedures behind both, the regional fitting log and the notices sent to customers who read another language. Document reference ZQ01-START. It is written once in Markdown and read both on screen and as a printed copy.

The picture below is the shape of every month: readings come in, statements go out, and the exceptions desk catches what does not fit.

<!-- feature:mermaid -->
```mermaid
flowchart LR
  reads[(Meter data store)] --> check{NodeKestrel: read for the period}
  check -->|yes| bill[Build the statement]
  check -->|no| est[Estimate from the profile]
  est --> bill
  bill --> issue([Statements issued on the 3rd])
  bill -.->|held for a check| hold[Exceptions desk]
```
<!-- /feature -->

<!-- feature:math -->
Every statement is priced the same way. For a supply with units $u$ at unit rate $r$, a standing charge $s$ for each of $d$ days and tax at rate $t$, the charge for the period is

$$ C = (1 + t)\left( u \cdot r + d \cdot s \right) $$
<!-- /feature -->

<!-- toc -->
[TOC]
<!-- /toc -->

<!-- part:report -->
## 1. Monthly operations report, March 2026

**Report period.** 1 March to 31 March 2026.

**Prepared for.** The board, and the quarterly return to the regulator.

**Data taken on.** 13 April 2026, from the billing platform and the meter data service.

**Status.** Final. This report is produced from the same data each month and sealed before filing. Document reference ZQ02.

### 1.1 Executive summary

March was a better month than February on every measure except the number of complaints still open.

The billing platform issued 1,421,000 statements on 3 March, which is 27,000 more than in February and above the 1,400,000 the board asked for. Of those, 1.6 per cent were built on an estimated read, down from 1.9 per cent, because 98.4 per cent of scheduled reads arrived remotely.

We opened 12,900 complaints and closed 12,640, a number equal to 98.0 per cent of those opened. That is above the 95 per cent target, but it still leaves 260 more open cases at the end of the month than at the start. Payments at the first attempt reached 98.2 per cent, and the time from a meter read to the statement that uses it fell from 34 hours to 31 hours.

The smart meter programme fitted 23,100 domestic meters, above the 21,000 a month the plan needs to finish by December 2027.

### 1.2 Metrics

| Measure | February | March | Change | Target |
|---------|---------:|------:|-------:|-------:|
| Statements issued | 1,394,000 | 1,421,000 | +1.9 % | 1,400,000 or more |
| Scheduled reads collected remotely | 98.1 % | 98.4 % | +0.3 pt | 98.0 % or more |
| Statements built on an estimate | 1.9 % | 1.6 % | -0.3 pt | 2.5 % or less |
| Complaints opened | 13,410 | 12,900 | -3.8 % | 13,000 or fewer |
| Complaints closed | 13,050 | 12,640 | -3.1 % | 95 % of those opened |
| Payments at the first attempt | 97.9 % | 98.2 % | +0.3 pt | 97.5 % or more |
| Hours from read to statement | 34 | 31 | -8.8 % | 36 or fewer |
| Smart meters fitted | 21,800 | 23,100 | +6.0 % | 21,000 a month |

Each measure is defined at the end of this report: statements issued[^issued], scheduled reads collected remotely[^remote], statements built on an estimate[^estimate], complaints opened[^opened], complaints closed[^closed], payments at the first attempt[^first], hours from read to statement[^hours] and smart meters fitted[^meters].

Percentage point changes are written as *pt*. The other changes are the change against February as a share of the February figure.

### 1.3 The statement run

Every account is billed from a read for the period if one is there, and from the profile for the property if it is not. Accounts that fail a check are held for the exceptions desk and billed by hand within two working days. In March, 1,398,264 accounts had a read for the period and 22,736 were billed from the profile, as the overview diagram at the start of this handbook shows.

### 1.4 Complaints

Complaints opened fell for the third month. The largest single reason was the statement that follows a meter exchange, where the old meter's closing read and the new meter's opening read arrive on different days.

| Reason | Opened in March | Share |
|--------|----------------:|------:|
| Statement after a meter exchange | 3,870 | 30.0 % |
| Estimated read disputed | 2,580 | 20.0 % |
| Payment or refund not received | 2,451 | 19.0 % |
| Time to reach an adviser | 1,935 | 15.0 % |
| Field visit missed or late | 1,161 | 9.0 % |
| Everything else | 903 | 7.0 % |
| Total | 12,900 | 100.0 % |

The meter exchange reason is expected to fall from May, when the closing and opening reads start to be taken on the same visit.

### 1.5 Risks

| Risk | Effect if it happens | Owner | Action this month |
|------|----------------------|-------|-------------------|
| Fitting partner capacity | The smart meter programme misses December 2027 | Metering lead | Third partner in contract review |
| Open complaints keep growing | The eight week obligation is missed in the next quarter | Customer platform | Ten more advisers from 20 April |
| Remote reads fall in poor weather | More statements on an estimate | Metering lead | Weekly watch on the three worst regions |

The open complaint stock grew by 260 cases in March. At that rate the eight week obligation is still met, but the regulatory reporting manager will bring a plan to the board if the stock grows in two more months.

### 1.6 Method and definitions

Figures are taken on the seventh working day after month end, so late corrections to the last two days of the month are included. The share of statements built on an estimate moves by about a tenth of a point over the following 60 days as corrections arrive, and this report is not restated when they do.

Business accounts are counted in every figure unless the definition says otherwise. Their reads arrive on a different cycle, so the hours from read to statement are measured on domestic accounts only.

### 1.7 Sign-off

| Role | Date |
|------|------|
| Regulatory reporting manager, prepared | 13 April 2026 |
| Billing product manager, checked | 14 April 2026 |
| Metering lead, checked | 14 April 2026 |
| Chief operating officer, approved | 15 April 2026 |

[^issued]: Statements sent to a customer in the monthly run, counted once per account. Reissued statements are not counted again.

[^remote]: Scheduled reads for the period that arrived through the meter data service, as a share of all scheduled reads for the period.

[^estimate]: Statements where no read for the period was available and the profile for the property was used instead.

[^opened]: Cases logged as a complaint by an adviser or through the portal, counted on the day they are opened.

[^closed]: Complaints closed in the month, whatever month they were opened in. The closed figure is not a subset of the opened figure.

[^first]: Direct debit and card payments that cleared at the first presentation, as a share of all payments presented in the month.

[^hours]: Median hours between the meter read and the statement that uses it, over domestic accounts billed in the month.

[^meters]: Domestic smart meters fitted and switched to remote reading in the month. A meter fitted but not yet switched is not counted.

<!-- part:statement -->
## 2. A customer statement, March 2026

The statement below is the one a typical dual fuel customer received on 1 April 2026. Document reference ZQ03.

**Statement date 1 April 2026. Period 1 March to 31 March 2026.**

| Your account | Detail |
|--------------|--------|
| Account number | 84 0192 6635 |
| Statement number | AG-2026-04-0840192 |
| Supply address | 14 Example Street, Leeds LS0 0AA |
| Electricity supply number | 99 0000 1234 567 |
| Gas supply number | 90 0001 2345 |
| Your plan | Ardleigh Fixed 24, prices held until 30 September 2027 |
| How you pay | Direct debit on the 17th of each month |

### 2.1 What you owe

| Line | Amount |
|------|-------:|
| Balance from your last statement | £152.40 |
| Payment received 17 March 2026 | -£150.00 |
| Balance brought forward | £2.40 |
| Charges for this period | £211.22 |
| **Amount due** | **£213.62** |

We will collect £213.62 by direct debit on Friday 17 April 2026. You do not need to do anything.

### 2.2 Your meter readings

Both readings below were taken by the meter itself, so no estimate was used.

| Supply | Reading on 1 March | Reading on 31 March | Used |
|--------|-------------------:|--------------------:|-----:|
| Electricity | 18,742 kWh | 19,084 kWh | 342 kWh |
| Gas | 4,218 m³ | 4,346 m³ | 128 m³ |

Gas is measured in cubic metres and charged in kilowatt hours. The 128 cubic metres you used became 1,432.6 kilowatt hours, rounded to 1,433[^gas].

<!-- feature:math -->
$$ \frac{128 \times 1.02264 \times 39.4}{3.6} = 1432.6 $$
<!-- /feature -->

### 2.3 Your charges

**Electricity**

| Line | How it is worked out | Amount |
|------|----------------------|-------:|
| Units used | 342 kWh at 24.50p a kWh | £83.79 |
| Standing charge | 31 days at 61.00p a day | £18.91 |
| **Electricity total** | | **£102.70** |

**Gas**

| Line | How it is worked out | Amount |
|------|----------------------|-------:|
| Units used | 1,433 kWh at 6.20p a kWh | £88.85 |
| Standing charge | 31 days at 31.00p a day | £9.61 |
| **Gas total** | | **£98.46** |

**Total for the period**

| Line | Amount |
|------|-------:|
| Electricity | £102.70 |
| Gas | £98.46 |
| Total before tax | £201.16 |
| Tax at 5 per cent | £10.06 |
| **Charges for this period** | **£211.22** |

### 2.4 How you compare with last year

| Supply | March 2025 | March 2026 | Change |
|--------|-----------:|-----------:|-------:|
| Electricity | 361 kWh | 342 kWh | -5.3 % |
| Gas | 1,608 kWh | 1,433 kWh | -10.9 % |

That is 11.0 kilowatt hours of electricity and 46.2 kilowatt hours of gas a day over the 31 days of the period.

### 2.5 How to pay

You can pay from your bank using the account number above as the reference, pay on the customer portal, or call us and pay by card. A payment made before the 17th reduces the amount we collect.

### 2.6 If something looks wrong

Call 0113 496 0123, Monday to Friday, 8am to 6pm, or write to help@example.com with your account number.

If we cannot put it right on the call we will open a complaint, tell you who is handling it, and reply within five working days. If eight weeks pass without an answer you are happy with, you can take the complaint to the independent complaints service for energy customers. Details are at https://example.com/complaints.

[^gas]: Cubic metres become kilowatt hours by multiplying by the volume correction factor of 1.02264 and by the calorific value of the gas delivered to your area in the period, here 39.4, then dividing by 3.6. The calorific value is published for each area every day.

<!-- part:switch -->
## 3. When a customer switches away: the contact centre procedure

This is the procedure an adviser follows when a customer, or the customer's new supplier, tells us that the supply is moving. It covers domestic accounts on *Ardleigh Flex* and *Ardleigh Fixed 24*. Business accounts follow the separate business procedure. Document reference ZQ04.

Read the whole path before you speak to the customer. The two points where a switch can be stopped are the meter check and the debt check, and both have to be explained in plain words on the call.

### 3.1 The path

<!-- feature:mermaid -->
```mermaid
flowchart TD
  req([NodeMerlin: switch request received]) --> ident[Check the account and the meter number]
  ident --> match{Meter details match the national record}
  match -->|no| fix[[Send the mismatch form to metering]]
  fix -.-> ident
  match -->|yes| cool{Inside the 14 day cooling off window}
  cool -->|yes| wait[Hold the switch until day 15]
  cool -->|no| debt{Balance over 500 pounds and older than 28 days}
  wait --> debt
  debt -->|no| read[Ask for a closing meter read]
  debt -->|yes| object[Raise an objection and call the customer]
  object --> plan{Customer agrees a payment plan}
  plan -->|yes| release[Withdraw the objection]
  plan -->|no| stop([Switch stopped and letter sent])
  release --> read
  read --> final([Final statement within six weeks])
```
<!-- /feature -->

### 3.2 The three decision points

**Meter details match the national record.** The meter number, the address and the meter type have to agree with the national record. If any one of them is wrong the switch will fail later, so we send the mismatch form to metering the same day and tell the customer the request is paused, not refused.

**Inside the 14 day cooling off window.** A customer who signed up in the last 14 days can change their mind. We hold the switch until day 15 and say so on the call.

**Balance over 500 pounds and older than 28 days.** Only these two conditions together allow an objection. A balance of 500 pounds that is 20 days old is not a reason to object, and neither is an older balance under 500 pounds.

### 3.3 What the adviser says and does

1. Confirm who is calling and read back the meter number.
2. Give the switch date, which is 5 working days from the request unless it is held.
3. If an objection is raised, say the amount, the age of the balance and what ends it: payment in full or an agreed plan.
4. Ask for a closing meter read on the switch date. A read given by the customer is used if it is inside 10 per cent of the expected figure.
5. Tell the customer the final statement arrives within six weeks and any credit is paid back to the account it came from.

> [!NOTE]
> An objection has to be withdrawn within one working day of the customer agreeing a plan. After that the new supplier has to start the request again.

### 3.4 Timings the customer can be told

| Step | Days | Counted in |
|------|-----:|------------|
| Request to switch date | 5 | Working days |
| Cooling off hold, if it applies | 14 | Calendar days |
| Objection raised to objection withdrawn | 1 | Working days |
| Switch date to final statement | 30 | Working days |

<!-- part:debit -->
## 4. Operations note: collecting the monthly direct debit

For the billing and payments teams, and for advisers who take calls about a returned payment. It describes the March 2026 run and it is the procedure until the note is replaced. Document reference ZQ05.

Statements go out ten working days before the direct debit is collected on the 17th, which is usually the 3rd of the month. Nothing is presented to a bank before that notice has been sent.

### 4.1 The March run in numbers

| Line | March 2026 |
|------|-----------:|
| Collections presented on 17 March | 1,118,000 |
| Value presented | £132.1 m |
| Paid at the first attempt | 1,097,876 |
| Share paid at the first attempt | 98.2 % |
| Returned unpaid | 20,124 |
| Paid at the second attempt on 31 March | 14,700 |
| Passed to the arrears team | 5,424 |

### 4.2 The run, step by step

<!-- feature:mermaid -->
```mermaid
sequenceDiagram
  participant B as Billing NodeHeron
  participant P as Payments
  participant K as Bank
  participant C as Customer

  B->>P: Collection file for 17 March
  P->>K: Present the collections
  K-->>P: File accepted
  P-->>B: Run reference

  Note over B,P: The customer notice goes out ten working days before the run

  loop Each working day until the run settles
    B->>P: Ask for the run status
    P-->>B: Counts so far
  end

  alt Paid
    P-->>B: Account marked paid
    B->>C: Receipt line on the next statement
  else Returned unpaid
    K-->>P: Return reason
    P-->>B: Return posted to the account
    B->>C: Notice of the second attempt on 31 March
  end
```
<!-- /feature -->

### 4.3 The failure path

A return reaches us one to three working days after the collection date. The account is put back into debit for the full amount and the customer is written to the same day.

1. The return is posted to the account and the payment date is cleared.
2. The customer gets a notice that names the amount, the reason given for the return and the date of the second attempt.
3. The second attempt runs on the last working day of the month.
4. If the second attempt is also returned, the account goes to the arrears team and the direct debit is cancelled after the third return in a rolling year.

> [!WARNING]
> Never present a second attempt in the same week as the first. The customer notice has to be out for three working days before the money is asked for again, and a bank may charge the customer twice if we present early.

### 4.4 What an adviser can say on a call

- The amount and the date we tried to collect.
- The reason the bank gave, in the bank's own words.
- The date of the second attempt, and that it can be moved once by up to ten days.
- That the customer can pay in full before the second attempt and the collection is then withdrawn.

Advisers read back the reason the bank gave and do not go beyond it. Why the bank decided that way is a question for the bank.

<!-- part:account -->
## 5. Domestic account structure: contact centre briefing

**Version 3.1. Effective Monday 8 June 2026. Owner: the billing product manager.** Document reference ZQ06.

This briefing replaces version 3.0. It is the one page an adviser keeps open while taking a call about a domestic account. It shows what sits under a single account, so the adviser knows which part of the account the caller is asking about before opening any system.

Business accounts are out of scope here. They are covered by the separate briefing for *Ardleigh Business Direct*.

### 5.1 The account at a glance

<!-- feature:mermaid -->
```mermaid
mindmap
  root((Domestic account NodeWren))
    Supply point
      Meter and serial number
      Address on record
      Connection date
      Read method
    Billing
      Ardleigh Fixed 24
        Standing charge
        Unit rate
        End of fixed term
      Ardleigh Flex
        Monthly price review
        Notice period
      Statement history
        Estimated reads flagged
        Reissued statements
    Payment
      Direct debit
        Monthly amount
        Next collection date
      Card on the portal
      Balance carried forward
    Contact
      Portal login
      Statements by email
      Complaints opened
      Engineer visits booked
```
<!-- /feature -->

### 5.2 Where each branch is held

| Branch | System of record | Who can change it |
|:-------|:-----------------|:------------------|
| Supply point | Meter data service | Metering team only |
| Billing | Billing platform | Adviser, with a team leader check on plan changes |
| Payment | Billing platform | Adviser |
| Contact | Customer portal | The customer, or an adviser on request |

### 5.3 What the numbers look like today

Of the 1,400,000 domestic accounts on the book:

- 812,000 accounts are on *Ardleigh Fixed 24*, which is 58.0 per cent.
- 571,000 accounts are on *Ardleigh Flex*, which is 40.8 per cent.
- 17,000 accounts are closing or not yet live, which is 1.2 per cent. These accounts do not receive a statement in the monthly run.

> [!NOTE]
> A caller who says "my bill is wrong" is almost always asking about one of two branches: the read method under Supply point, or the unit rate under Billing. Ask which one before you open a case.

### 5.4 Call handling rules

1. Confirm the supply point first. One address can hold two supply points.
2. If the last statement used an estimated read, say so before discussing the amount. The statement itself says it on page one.
3. A plan change takes effect from the next statement date, which is usually the 3rd of the month. It is never backdated by an adviser.
4. A complaint is opened in the portal, not in the billing platform.

### 5.5 Before your next shift

- [x] Read version 3.1 of this briefing
- [x] Complete the plan comparison exercise
- [ ] Sit in on two calls about estimated reads
- [ ] Confirm with your team leader that your plan change permission is active

Version 3.2 will add the branch for prepayment accounts, once the metering team confirms the read method names. Target date: Monday 6 July 2026.

<!-- part:rollout -->
## 6. Smart meter rollout: programme status for the board

Prepared by the metering team for the board meeting of 14 April 2026. It covers the programme to 31 March 2026 and the twenty one months that are left. Document reference ZQ07.

### 6.1 Where the programme stands

The plan is to fit every remaining domestic meter and business site by 31 December 2027. Three fifths of the work is done.

| Line | Plan to 31 December 2027 | Fitted to 31 March 2026 | Share | Left to fit |
|------|------------------------:|------------------------:|------:|------------:|
| Domestic meters | 1,120,000 | 679,000 | 60.6 % | 441,000 |
| Business sites | 31,000 | 19,870 | 64.1 % | 11,130 |

To finish on time we need 21,000 domestic meters and 530 business sites in each of the twenty one months from April. In March we fitted 23,100 domestic meters and 600 business sites, so the run rate is ahead of what the plan needs.

### 6.2 The programme in three phases

<!-- feature:mermaid -->
```mermaid
timeline
    title Smart meter rollout, January 2023 to December 2027
    section Phase 1, 2023 to 2025
        Start : First region opened : Install slots on the customer portal
        Build : 612,700 homes fitted : Two fitting partners signed
    section Phase 2, 2026
        Scale : All three regions running : 23,100 homes fitted in March
        Read : Remote reads at 98.4 per cent : Manual visits stood down
    section Phase 3, 2027
        Business : 11,130 business sites left to fit
        Close : Last region finished in December : Programme report to the board
```
<!-- /feature -->

### 6.3 What the board is asked to note

1. The run rate is 10 per cent above the monthly figure the plan needs.
2. Business sites are the slower line and now carry two fitting crews instead of one.
3. No change to the December 2027 end date is proposed.

> [!IMPORTANT]
> The rate needed from April leaves no room for a month of lost capacity. If a fitting partner is lost for a month, the end date moves into the first quarter of 2028 and the metering lead will bring a revised plan.

### 6.4 Risks the metering lead is watching

**Access refusals.** Homes where nobody is in for two booked visits. Running at 3.4 per cent of bookings, against 4.1 per cent last year.

**Crew supply.** Two partners cover all three regions. A third partner is in contract review and would start in June.

**Old meter stock.** Sites on meters fitted before 2004 need a full board change and take two slots, not one.

<!-- part:adr -->
## 7. ADR 17: one document service for statements, contracts and filings

| Field | Value |
|:------|:------|
| Status | Accepted |
| Decided | Tuesday 19 May 2026 |
| Owner | Customer platform team |
| Consulted | Billing, Metering, Regulatory reporting |
| Supersedes | ADR 09, separate document builders per team |

### 7.1 Context

Three teams produce customer-facing documents. Billing produces about 1,421,000 statements in the monthly run. Customer platform produces about 48,000 supply contracts a month for renewals and new connections. Regulatory reporting produces one filing a quarter. That is around 1,469,000 documents in a normal month. Document reference ZQ08.

Until now each team built its own documents. The three builders drifted apart: the statement and the contract showed the same account number in two different formats, and the filing had no archive copy at all. ADR 09 allowed this. It no longer works.

### 7.2 Decision

All three document kinds are produced by one document service, owned by the customer platform team. Billing and Regulatory reporting call it. They do not build documents themselves.

### 7.3 System context

<!-- feature:mermaid -->
```mermaid
C4Context
title Issuing a monthly statement
Person(customer, "Customer", "Reads the statement and pays the balance")
Enterprise_Boundary(ag, "Ardleigh Grid") {
  System(billing, "Billing platform", "Prices the month and orders statements")
  System(docs, "Document service", "Builds statements, contracts and filings")
  System(portal, "Customer portal", "Where the customer reads and pays")
  SystemDb(archive, "Archive", "Keeps what the regulator may ask for")
  SystemQueue(runq, "Job queue", "The monthly run, account by account")
}
System_Ext(meters, "Meter data service", "Remote readings from the meter network")
System_Ext(payments, "Payment provider", "Collects the direct debit")
Rel(customer, portal, "Opens the statement", "HTTPS")
Rel(portal, docs, "Requests the statement copy", "HTTPS")
Rel(meters, billing, "Sends the monthly reading", "HTTPS")
Rel(billing, runq, "Queues each account")
Rel(runq, docs, "Dispatches one account at a time")
Rel(billing, docs, "Orders the statement", "internal call")
Rel(docs, archive, "Files the finished document")
Rel(billing, payments, "Requests the collection", "HTTPS")
```
<!-- /feature -->

### 7.4 Options considered

| Option | Cost to build | Risk | Why not |
|:-------|:--------------|:-----|:--------|
| Keep three builders | None | High | The drift that caused this decision stays |
| One service, three teams own it jointly | Medium | High | No single owner on the night of the run |
| One service, customer platform owns it | Medium | Medium | Chosen |

### 7.5 Consequences

- Every document will land in the archive by the same path, the filing included once it moves across in July. The regulatory reporting manager then stops keeping a private copy.
- The document service becomes part of the monthly run. Its on-call rota now covers the run window on the 1st and 2nd of the month[^rota].
- Billing loses the ability to change statement wording without the customer platform team. This is intended.
- Two document builders are retired. The work is tracked on the platform board.

[^rota]: The run window and the escalation path are in the billing run runbook, version 6.2.

> [!IMPORTANT]
> The document service is now a single point of failure for the monthly run. The capacity headroom that makes this acceptable is set out in the runbook and is reviewed before every run.

- [x] Agree the decision with the three teams
- [x] Move contract production onto the document service
- [ ] Move the quarterly filing onto the document service, before the filing due on Monday 20 July 2026
- [ ] Retire the last billing-side builder, target Tuesday 30 June 2026

<!-- part:runbook -->
## 8. Runbook: the monthly billing run

**Version 6.2. Reviewed Tuesday 26 May 2026. Owner: the billing product manager. On-call: billing, plus customer platform for the document service.** Document reference ZQ09.

This runbook covers one thing: the monthly run that prices every account and produces every statement. It is used by the engineer on call on the night of the run. Meter collection, direct debit collection and the quarterly filing have their own runbooks.

The June run starts at 20:00 on Monday 1 June 2026 and must finish by 08:00 on Tuesday 2 June 2026. Statements reach customers on Wednesday 3 June 2026.

### 8.1 Where the run executes

<!-- feature:mermaid -->
```mermaid
architecture-beta
title Where the monthly billing run executes
group edge(cloud)[Front door]
service cdn(internet)[Content network] in edge
service lb(server)[Load balancer] in edge
group app(cloud)[Billing]
service api(server)[Billing service] in app
service queue(server)[Job queue] in app
service docs(server)[Document service NodeOsprey] in app
group data(cloud)[Data]
service archive(disk)[Archive] in data
service meters(database)[Meter data store] in data
cdn:R --> L:lb
lb:R --> L:api
api:R --> L:queue
queue:R --> L:docs
docs:R --> L:archive
meters:L --> R:archive
```
<!-- /feature -->

The front door carries portal traffic only. The run itself never passes through it. The run is started by the billing service, which fills the job queue with one message per account and lets the document service drain it. The whole book is billed in a single cycle by design, so every account is priced from the same set of prices and the same night's readings.

### 8.2 What the run has to produce

| Plan | Statements | Share |
|:-----|-----------:|------:|
| Ardleigh Fixed 24 | 812,000 | 57.1% |
| Ardleigh Flex | 571,000 | 40.2% |
| Ardleigh Business Direct | 38,000 | 2.7% |
| **Total** | **1,421,000** | **100.0%** |

### 8.3 Capacity

| Fact | Value |
|:-----|:------|
| Run window | 20:00 Mon 1 June to 08:00 Tue 2 June, 12 hours |
| Document service workers | 12 |
| Statements per worker per hour | 13,000 |
| Combined rate | 156,000 per hour, about 43 per second |
| Time needed at the full rate | 9 hours 7 minutes |
| Spare inside the window | 2 hours 53 minutes |
| Rate with one worker lost | 143,000 per hour, 9 hours 56 minutes needed |
| Rate with two workers lost | 130,000 per hour, 10 hours 56 minutes needed |
| Readings pulled from the meter data store | about 520 per second, twelve months per account |
| Documents written to the archive | 1,421,000, one per statement |

The run therefore survives the loss of one worker with time to spare. With two workers lost it still finishes inside the window, in 10 hours 56 minutes, but it falls behind the 02:00 checkpoint, and that is the escalation trigger below.

> [!WARNING]
> Do not add workers during a run to catch up. Above twelve workers the meter data store becomes the limit and the whole run slows down. Drop accounts into the next batch instead.

### 8.4 Before you start

- [x] Confirm the meter collection for the month closed at 18:00
- [x] Confirm the archive has free space for the run
- [ ] Confirm all twelve workers report healthy
- [ ] Confirm the job queue is empty before the first message is written

### 8.5 If the run falls behind

1. At 02:00, check the count of finished statements. Below 850,000 means the run is behind schedule.
2. Confirm how many workers are running. Eleven is acceptable. Ten or fewer is not.
3. If two or more workers are lost, page the customer platform on-call. The document service is theirs.
4. If the run cannot finish by 08:00, hold the remainder and tell the contact centre before 07:00. A statement delayed by a day is acceptable. A wrong statement is not.
5. Never restart a run from the beginning. The queue is drained account by account and a restart issues duplicate statements.

### 8.6 Checks the engineer on call runs

The checks below are the ones the runbook asks for at 20:00, 02:00 and 07:00. They are short on purpose: each one answers a single question and prints one line.

```sql
-- How far has the run got? One row per plan.
SELECT plan_name,
       count(*)                                   AS accounts,
       count(*) FILTER (WHERE statement_id IS NOT NULL) AS finished,
       round(100.0 * count(*) FILTER (WHERE statement_id IS NOT NULL) / count(*), 1) AS pct
FROM   run_accounts
WHERE  run_month = DATE '2026-06-01'
GROUP  BY plan_name
ORDER  BY plan_name;
```

```python
from decimal import Decimal, ROUND_HALF_UP

VOLUME_CORRECTION = Decimal("1.02264")

def gas_kwh(cubic_metres: Decimal, calorific_value: Decimal) -> Decimal:
    """Convert a gas reading in cubic metres to kilowatt hours, as on the statement."""
    kwh = cubic_metres * VOLUME_CORRECTION * calorific_value / Decimal("3.6")
    return kwh.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)

def behind_schedule(finished: int, hour: int) -> bool:
    """True when the 02:00 checkpoint is missed."""
    return hour >= 2 and finished < 850_000

assert gas_kwh(Decimal("128"), Decimal("39.4")) == Decimal("1432.6")
```

```yaml
run:
  month: 2026-06
  window:
    start: "2026-06-01T20:00:00+01:00"
    end: "2026-06-02T08:00:00+01:00"
  workers: 12
  checkpoints:
    - at: "02:00"
      finished_at_least: 850000
      on_miss: page-customer-platform
    - at: "07:00"
      on_miss: tell-contact-centre
  restart_from_beginning: false
```

```bash
#!/bin/sh
# Hold the remainder of the run and leave a note for the contact centre.
set -eu
month="2026-06"
held=$(run-admin hold --month "$month" --remaining)
printf 'Held %s accounts from the %s run at %s\n' "$held" "$month" "$(date +%H:%M)" \
  | run-admin note --to contact-centre
```

<!-- part:filing -->
## 9. Quarterly compliance filing, first quarter 2026

### 9.1 Filing details

| Field | Entry |
|-------|-------|
| Supplier reference held by the regulator | AG-0147 |
| Filing reference | AG-Q1-2026-RET-03 |
| Period covered | 1 January to 31 March 2026 |
| Due date | 20 April 2026 |
| Date submitted | 16 April 2026 |
| Data taken on | 10 April 2026 |
| Prepared by | Regulatory reporting manager |
| Contact for questions | report@example.com, 0113 496 0123 |

The filed copy is sealed with the company certificate and archived unchanged alongside the submission record. Document reference ZQ10.

### 9.2 Declaration

The figures in this filing are taken from the billing platform and the meter data service on 10 April 2026 and cover the period named above. They are prepared on the same basis as the filing for the previous quarter. Where a measure depends on a period that ends after the quarter, the earlier quarter is used and the table says so.

One obligation was not met. The reason and the action taken are set out under the table.

### 9.3 Activity in the quarter

| Line | First quarter 2026 |
|------|-------------------:|
| Statements issued | 4,195,000 |
| Scheduled meter reads | 4,251,000 |
| Reads collected remotely | 4,175,000 |
| Complaints opened | 40,090 |
| Complaints closed | 38,930 |
| Smart meters fitted | 66,300 |

### 9.4 Results against the obligations

| Obligation | Measured on | Required | Result | Met |
|------------|-------------|---------:|-------:|-----|
| Statement issued within five working days of the scheduled read | 4,170,000 of 4,195,000 statements | 99.0 % | 99.4 % | Yes |
| Scheduled reads collected remotely | 4,175,000 of 4,251,000 reads | 95.0 % | 98.2 % | Yes |
| Complaints closed within eight weeks of opening | 40,672 of 41,760 complaints | 95.0 % | 97.4 % | Yes |
| Final statement issued within six weeks of supply ending | 30,630 of 31,480 accounts | 98.0 % | 97.3 % | No |
| Smart meters fitted against the programme plan | 66,300 against 63,000 planned | 100 % | 105.2 % | Yes |
| Supply interruption notice sent within one working day | 2,318 of 2,322 notices | 99.0 % | 99.8 % | Yes |

The complaints row is measured on complaints opened in the quarter to 31 December 2025, because eight weeks from a complaint opened in March has not yet passed. Every other row is measured on the quarter covered by this filing.

### 9.5 The obligation that was not met

Final statements were issued within six weeks for 30,630 of the 31,480 accounts that left us in the quarter, which is 97.3 per cent against the required 98.0 per cent. The 850 late accounts were almost all sites where the closing read had to be collected by a field visit after the supply had already moved.

Two things have been changed. From 1 April a closing read is asked for on the switch call and accepted if it is inside 10 per cent of the expected figure. From 1 May the closing read and the new meter's opening read are taken on the same visit. The regulatory reporting manager will report the April and May figures in the next filing.

### 9.6 Signatories

| Role | Statement | Date |
|------|-----------|------|
| Regulatory reporting manager | Prepared this filing from the systems named above | 14 April 2026 |
| Chief operating officer | Approved the filing for submission | 16 April 2026 |

<!-- part:requirements -->
## 10. Billing accuracy and the quarterly filing: requirements and verification

**Version 2.4. Quarter covered: 1 April to 30 June 2026. Owner: the regulatory reporting manager. Filing due Monday 20 July 2026.** Document reference ZQ16.

This sheet is the control document for two obligations. The first is that a statement bills what the meter actually recorded. The second is that the quarterly return reaches the regulator by the due date. Every requirement below names the method that verifies it and the evidence kept for the audit file.

### 10.1 Requirements

<!-- feature:mermaid -->
```mermaid
requirementDiagram

requirement accuracy {
  id: 1
  text: Every statement bills the meter reading for the period.
  risk: high
  verifymethod: test
}

functionalRequirement estimate_flag {
  id: 1.1
  text: A statement built on an estimate says so on page one.
  risk: high
  verifymethod: test
}

functionalRequirement reissue_trail {
  id: 1.2
  text: A reissued statement records the reason and the original.
  risk: medium
  verifymethod: test
}

performanceRequirement filing_deadline {
  id: 2
  text: The quarterly return is signed off four days before the due date.
  risk: medium
  verifymethod: test
}

element checks {
  type: "test suite"
  docref: "billing/monthly-run-checks"
}

element sampling {
  type: "test suite"
  docref: "regulatory/quarterly-sample"
}

element platform {
  type: system
  docref: "billing-platform"
}

element calendar {
  type: control
  docref: "regulatory/filing-calendar"
}

accuracy - contains -> estimate_flag
accuracy - contains -> reissue_trail
checks - verifies -> estimate_flag
sampling - verifies -> reissue_trail
checks - verifies -> accuracy
calendar - verifies -> filing_deadline
platform - satisfies -> accuracy
```
<!-- /feature -->

### 10.2 Verification and result this quarter

| Id | Requirement | Method | Limit | Result |
|:---|:------------|:-------|:------|:-------|
| 1 | Statement bills the recorded reading | Automated check on every statement | 1 reissue for a pricing error in every 10,000 statements | 384 reissues in 4,263,000 statements, about 1 in 11,100 |
| 1.1 | Estimate flagged on page one | Automated check, plus a sample read by hand | No unflagged estimate | 63,945 statements carried an estimate, all flagged; 400 sampled by hand, all correct |
| 1.2 | Reissue records reason and original | Quarterly sample review | Every reissue traceable | All 384 traceable |
| 2 | Return signed off before the due date | Calendar control | Four days | Sign-off booked for Thursday 16 July 2026 |

### 10.3 Statements in the quarter

| Run | Statements |
|:----|-----------:|
| April 2026 | 1,419,000 |
| May 2026 | 1,423,000 |
| June 2026 | 1,421,000 |
| **Total** | **4,263,000** |

The reissue limit for the quarter is therefore 426 statements. The 384 recorded leave 42 of headroom.

### 10.4 Supporting figures for the return

- 98.5 per cent of meters were read remotely. The remaining 1.5 per cent produced the 63,945 estimated statements counted above.
- 98.3 per cent of direct debits were collected on the first attempt.
- 37,600 complaints were opened and 36,850 were closed, which is 98.0 per cent. 750 more cases were open at the end of the quarter than at the start[^open].

[^open]: The open stock stood at 4,910 cases at the end of the quarter and none is older than 40 days. The age profile is in the complaints appendix of the return.

> [!CAUTION]
> Requirement 1.1 has no manual fallback. If the automated check is unavailable on the night of a run, the run is held rather than issued unchecked.

### 10.5 Path to the filing

- [x] Freeze the quarter's data, Wednesday 1 July 2026
- [x] Run the sample review of reissued statements
- [ ] Internal review with billing and metering, Monday 13 July 2026
- [ ] Sign-off by the regulatory reporting manager, Thursday 16 July 2026
- [ ] File the return, Monday 20 July 2026

Version 2.5 adds the prepayment accounts, which enter the run from August and change the estimate figure. The reissue limit is unchanged.

<!-- part:exceptions -->
## 11. Exceptions desk register, March 2026

Every account the March run held for a check is listed below with the reason it was held, the day it was cleared and what was done. The desk clears a held account within two working days; the register shows where that slipped. Document reference ZQ17.

@@EXCEPTIONS@@

Of the held accounts in the register, most were cleared on the next working day. Accounts held for a meter exchange took longest, because the desk waits for the closing read of the old meter before the statement is built.

<!-- part:faq -->
## 12. Questions advisers are asked most often

The contact centre collects the questions that come up most often on calls about statements and switching. The answers below are the ones advisers give; each one is checked by the billing product manager before it goes into this handbook. Document reference ZQ18.

**Why is my statement higher than last month?** Most often because the period was longer, the weather was colder or the previous statement was built on an estimate that was too low. Look at the readings table first: if both readings were taken by the meter, the units are what the meter recorded.

**Why does my statement say the read was estimated?** The meter did not send a reading for the period, usually because the signal from the property was weak. The units come from the annual profile of the property and are corrected on the next statement that has an actual read.

**Can I give my own meter reading?** Yes. A reading given on the portal or on a call is used if it is inside 10 per cent of the figure we expect. Outside that range an adviser asks for a photo of the meter before it is used.

**When will the direct debit be taken?** On the 17th of the month, or the next working day when the 17th falls on a weekend or a bank holiday. The statement arrives at least ten working days before.

**Can I change the date of my direct debit?** Yes, once in any twelve months, to any day between the 1st and the 28th. The change applies from the next statement.

**What happens if a payment is returned?** We write to you the same day with the amount, the reason the bank gave and the date of a second attempt, which is the last working day of the month.

**Why has my monthly amount changed?** The monthly amount is reviewed every six months against what you used. If the balance would be more than one month's amount in credit or in debit at the end of the year, the amount is changed and we tell you why.

**Can I get a refund of my credit?** Yes. Any credit above one month's amount can be refunded on request, to the account the payments came from, within ten working days.

**How do I read a smart meter?** Press the button marked A on the meter until the display shows the reading in kilowatt hours. For gas, the reading is in cubic metres and the statement converts it.

**My smart meter has stopped sending readings. What should I do?** Nothing at first. Most meters reconnect within a few days. If the next statement is built on an estimate, give us a reading on the portal and we will book a check.

**Why does the gas line show kilowatt hours when my meter shows cubic metres?** Gas is sold by the energy it carries, not by its volume. The statement shows both figures and the conversion in the footnote.

**What is the standing charge?** A fixed daily amount that covers keeping the supply connected, whatever you use. It is set out on every statement as the number of days times the daily rate.

**What does the fixed price on Ardleigh Fixed 24 cover?** The unit rate and the standing charge, until the end date on the statement. Tax is charged at the rate in force on the day of the statement.

**What happens when my fixed term ends?** We write to you between 42 and 49 days before the end date with the plans available. If you do nothing, the account moves to Ardleigh Flex.

**How long does a switch take?** Five working days from the request, unless the cooling off hold applies or an objection is raised.

**Why was my switch stopped?** A switch can only be stopped when the balance is over 500 pounds and older than 28 days, or when the meter details do not match the national record. The letter names which.

**How do I make a complaint?** Call us, write to us or open a complaint on the portal. We tell you who is handling it and reply within five working days.

**Who can I go to if I am not happy with the answer?** After eight weeks, or sooner if we have sent our final answer, you can take the complaint to the independent complaints service for energy customers.

**Can I have my statement in another language?** Yes. The customer notices in this handbook show the languages we send today. Ask an adviser and every future statement comes with the notice in your language.

**Can I have my statement in large print or braille?** Yes. Ask an adviser once and every statement comes in the format you asked for, at no cost.

<!-- part:glossary -->
## 13. Glossary

The terms below are used across the documents in this handbook with the meaning given here. Document reference ZQ19.

**Account.** One customer's agreement with us for one or more supply points at one address.

**Adviser.** A member of the contact centre who takes calls and messages from customers.

**Annual profile.** The expected share of a year's consumption that falls in each month, used to estimate units when no read arrives.

**Arrears team.** The team that contacts customers whose balance is overdue after two returned payments.

**Board.** The board of directors of Ardleigh Grid, which receives the monthly report.

**Calorific value.** The energy carried by a cubic metre of gas in an area on a day, published daily.

**Closing read.** The meter reading taken on the day a supply moves to another supplier.

**Complaint.** Any expression of dissatisfaction that the customer wants us to act on, logged on the day it is made.

**Cooling off window.** The 14 calendar days after signing up in which a customer can cancel without a fee.

**Direct debit.** A collection from the customer's bank account on a set day each month, made after a notice.

**Document service.** The internal service that builds statements, contracts and filings for every team.

**Estimated read.** Units worked out from the annual profile when the meter did not send a reading.

**Exceptions desk.** The team that clears accounts held by a check in the monthly run.

**Final statement.** The last statement of an account that has left, due within six weeks of the supply ending.

**Fitting partner.** A company contracted to fit smart meters for us in one or more regions.

**Job queue.** The list of accounts the monthly run works through, one message per account.

**Meter data service.** The service that collects remote readings from smart meters.

**Monthly run.** The overnight process that prices every account and produces every statement.

**National record.** The register of meter points, addresses and meter types held for the whole market.

**Objection.** A request to stop a switch, allowed only for a balance over 500 pounds and older than 28 days.

**Opening read.** The first reading of a newly fitted meter.

**Portal.** The customer website where statements are read, readings are given and payments are made.

**Regulator.** The body that sets the obligations reported in the quarterly filing.

**Reissued statement.** A statement replaced after an error, with the reason and the original kept.

**Remote read.** A reading sent by the meter itself through the meter data service.

**Run window.** The hours in which the monthly run must start and finish, from 20:00 to 08:00.

**Smart meter.** A meter that sends its readings remotely and shows usage on its display.

**Standing charge.** The fixed daily amount for keeping a supply connected.

**Statement.** The monthly document that shows readings, charges and the amount due.

**Supply point.** One metered connection for electricity or gas at an address.

**Switch.** The move of a supply point from one supplier to another.

**Unit rate.** The price of one kilowatt hour of electricity or gas.

**Volume correction factor.** The fixed factor of 1.02264 that corrects a gas volume for temperature and pressure.

<!-- part:longtable -->
## 14. Regional fitting log, January to March 2026

The fitting log lists every crew week of the quarter: the region, the week, the meters fitted, the visits that failed and what the crew lead wrote in the notes. It is the source of the fitted figures in the rollout status above. Document reference ZQ11.

@@LONGTABLE@@

The log is closed for the quarter. Corrections after 10 April 2026 go into the second quarter's log with a pointer to the row they correct.

<!-- part:math -->
<!-- feature:math -->
## 15. How the figures are worked out

The pricing team keeps the formulas behind the statement and the report in one place, so that the contact centre, the board and the regulator read the same arithmetic. Document reference ZQ12-MATH.

### 15.1 Gas units

A gas reading in cubic metres $V$ becomes kilowatt hours with the volume correction factor $k = 1.02264$ and the calorific value $\mathrm{CV}$ of the area:

$$ E_{\mathrm{gas}} = \frac{V \cdot k \cdot \mathrm{CV}}{3.6} $$

### 15.2 Charges for a period

For each supply $j$ with units $u_j$, unit rate $r_j$ and standing charge $s_j$ over $d$ days, the charges before and after tax at rate $t$ are

$$ C_{\mathrm{net}} = \sum_{j=1}^{2} \left( u_j r_j + d\, s_j \right), \qquad C = (1 + t)\, C_{\mathrm{net}} $$

### 15.3 Estimated reads

When no read arrives, the units for the period come from the annual profile of the property. With an annual consumption $A$ and the share $p_m$ of the year that falls in month $m$, the estimate is $\hat{u}_m = A \cdot p_m$, where $\sum_{m=1}^{12} p_m = 1$.

### 15.4 The share of remote reads

The remote read share over $n$ scheduled reads with $x$ remote is $\hat{p} = x / n$. Its 95 per cent interval, used in the board report, is

$$ \hat{p} \pm 1.96 \sqrt{\frac{\hat{p}\,(1 - \hat{p})}{n}} $$

For March, $n = 1{,}421{,}000$ and $\hat{p} = 0.984$, so the interval is about $\pm 0.0002$.

### 15.5 When an objection is allowed

With a balance $b$ in pounds and its age $a$ in days, the switch procedure allows an objection only when both conditions hold:

$$ \mathrm{object}(b, a) = \begin{cases} 1 & b > 500 \text{ and } a > 28 \\ 0 & \text{otherwise} \end{cases} $$

### 15.6 Programme run rate

With $N$ meters left to fit and $T$ months left, the monthly rate the plan needs is $N / T$. For domestic meters on 31 March 2026, $N = 441{,}000$ and $T = 21$, so the plan needs $21{,}000$ a month. The headroom of the March rate $R$ is

$$ h = \frac{R - N/T}{N/T} = \frac{23{,}100 - 21{,}000}{21{,}000} = 0.10 $$

### 15.7 Region weights

The three regions are weighted by their remaining meters when the board report quotes one programme figure:

$$ w = \begin{pmatrix} w_1 \\ w_2 \\ w_3 \end{pmatrix} = \frac{1}{441} \begin{pmatrix} 162 \\ 151 \\ 128 \end{pmatrix}, \qquad \sum_{i=1}^{3} w_i = 1 $$
<!-- /feature -->

<!-- part:arabic -->
<!-- feature:arabic -->
## 16. Customer notice in Arabic

Notice reference ZQ13-AR. Sent with the statement to customers who asked for Arabic.

### إشعار للعملاء: كيف تقرأ كشف حساب الطاقة

يشرح هذا الإشعار كيف تقرأ كشف حساب الطاقة الشهري من أردلي غريد. يصل الكشف في اليوم الثالث من كل شهر، ويُحصَّل المبلغ بالخصم المباشر في اليوم السابع عشر.

في الصفحة الأولى تجد رقم حسابك وعنوان التوريد والمبلغ المستحق. إذا كانت القراءة تقديرية فستجد ذلك مكتوبًا بوضوح بجانب القراءة.

تُقاس الكهرباء بالكيلوواط ساعة، ويُقاس الغاز بالمتر المكعب ثم يُحوَّل إلى كيلوواط ساعة باستخدام معامل تصحيح الحجم والقيمة الحرارية للغاز في منطقتك.

إذا كان لديك سؤال عن الكشف، اتصل بنا من الاثنين إلى الجمعة بين الساعة الثامنة صباحًا والسادسة مساءً، أو اكتب إلينا مع ذكر رقم حسابك.

إذا لم نتمكن من حل المشكلة أثناء المكالمة فسنفتح شكوى ونخبرك باسم الموظف المسؤول عنها، ونرد عليك خلال خمسة أيام عمل. وإذا مرت ثمانية أسابيع دون رد يرضيك، يمكنك أن ترفع الشكوى إلى خدمة الشكاوى المستقلة لعملاء الطاقة.

عند الانتقال إلى مورد آخر نطلب منك قراءة ختامية للعداد، ونرسل الكشف النهائي خلال ستة أسابيع، ونعيد أي رصيد دائن إلى الحساب الذي جاء منه.

| البند | المبلغ |
|-------|-------:|
| الرصيد من الكشف السابق | ١٥٢٫٤٠ جنيه |
| الدفعة المستلمة | ١٥٠٫٠٠ جنيه |
| رسوم هذه الفترة | ٢١١٫٢٢ جنيه |
| المبلغ المستحق | ٢١٣٫٦٢ جنيه |

تذكّر أن الأسعار في خطة أردلي الثابتة ٢٤ محفوظة حتى ٣٠ سبتمبر ٢٠٢٧.
<!-- /feature -->

<!-- part:cjk -->
<!-- feature:cjk -->
## 17. Customer notices in Chinese, Japanese and Korean

Notice reference ZQ14-CJK. Sent with the statement to customers who asked for these languages.

### 能源账单说明（中文）

本通知说明如何阅读阿德利电网的月度能源账单。账单在每月三日寄出，费用于每月十七日通过直接借记扣款。

账单第一页列出您的账户号码、供电地址和应付金额。如果读数是估算的，读数旁边会清楚注明。

电力以千瓦时计量。燃气以立方米计量，再按体积修正系数和您所在地区的燃气热值换算为千瓦时。

如对账单有疑问，请在周一至周五上午八点至下午六点致电我们，或来信并注明您的账户号码。如果通话中无法解决问题，我们将登记投诉，告知负责人的姓名，并在五个工作日内答复。

### エネルギー明細書のご案内（日本語）

このお知らせでは、アードリー・グリッドの月次エネルギー明細書の読み方を説明します。明細書は毎月三日に発行され、料金は十七日に口座振替で引き落とされます。

一ページ目には、お客様番号、供給地点の住所、ご請求金額が記載されています。推定検針の場合は、検針値の横にその旨を明記しています。

電気はキロワット時で計量します。ガスは立方メートルで計量し、体積補正係数とお住まいの地域のガスの発熱量を用いてキロワット時に換算します。

他社へ切り替える場合は、最終検針値をお知らせください。最終明細書は六週間以内にお送りし、残高があれば元の口座へ返金します。

### 에너지 명세서 안내 (한국어)

이 안내문은 아들리 그리드의 월간 에너지 명세서를 읽는 방법을 설명합니다. 명세서는 매월 3일에 발송되며 요금은 17일에 자동이체로 출금됩니다.

첫 페이지에는 고객 번호, 공급 주소, 청구 금액이 적혀 있습니다. 추정 검침인 경우 검침값 옆에 분명하게 표시됩니다.
<!-- /feature -->

<!-- part:devanagari -->
<!-- feature:devanagari -->
## 18. Customer notice in Hindi

Notice reference ZQ15-HI. Sent with the statement to customers who asked for Hindi.

### ग्राहकों के लिए सूचना: अपना मासिक ऊर्जा विवरण कैसे पढ़ें

यह सूचना बताती है कि आर्डली ग्रिड का मासिक ऊर्जा विवरण कैसे पढ़ें। विवरण हर महीने की तीन तारीख को भेजा जाता है, और राशि सत्रह तारीख को डायरेक्ट डेबिट से ली जाती है।

पहले पृष्ठ पर आपका खाता क्रमांक, आपूर्ति का पता और देय राशि लिखी होती है। यदि रीडिंग अनुमानित है, तो यह रीडिंग के पास स्पष्ट रूप से लिखा होता है।

बिजली किलोवाट घंटे में मापी जाती है। गैस घन मीटर में मापी जाती है और फिर आयतन सुधार गुणांक तथा आपके क्षेत्र की गैस के ऊष्मीय मान से किलोवाट घंटे में बदली जाती है।

यदि विवरण के बारे में आपका कोई प्रश्न है, तो सोमवार से शुक्रवार सुबह आठ बजे से शाम छह बजे तक हमें फ़ोन करें, या अपना खाता क्रमांक लिखकर हमें पत्र भेजें।

यदि कॉल पर समस्या हल नहीं होती, तो हम शिकायत दर्ज करेंगे, आपको ज़िम्मेदार व्यक्ति का नाम बताएँगे और पाँच कार्य दिवसों में उत्तर देंगे।

किसी दूसरे आपूर्तिकर्ता पर जाने पर हम अंतिम मीटर रीडिंग माँगते हैं, छह सप्ताह के भीतर अंतिम विवरण भेजते हैं, और कोई भी शेष राशि उसी खाते में लौटाते हैं जिससे वह आई थी।
<!-- /feature -->

<!-- part:end -->
## 19. About this handbook

This handbook is reissued when any of the documents in it changes. The version printed here was put together on 15 April 2026 from the documents signed off for March. End reference ZQ01-END.

*Ardleigh Grid is an invented company. All names and figures are illustrative.*
