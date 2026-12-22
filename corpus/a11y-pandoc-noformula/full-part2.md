---
title: "Ardleigh Grid operations handbook, March 2026 (part 2)"
lang: en-GB
language: en-GB
---

# Ardleigh Grid operations handbook, March 2026 (part 2)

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

```{.mermaid caption="Smart meter rollout, 2023 to 2027. Phase 1, 2023 to 2025: the first region opened and 612,700 homes were fitted. Phase 2, 2026: all three regions run, 23,100 homes were fitted in March and remote reads reach 98.4 per cent. Phase 3, 2027: 11,130 business sites are left to fit and the last region closes in December."}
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

```{.mermaid caption="Systems that issue a monthly statement. The billing platform receives monthly readings from the meter data service, queues each account and orders the statement from the document service, which files it in the archive. The customer opens the statement on the portal. Billing asks the payment provider to collect the direct debit."}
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

## 8. Runbook: the monthly billing run

**Version 6.2. Reviewed Tuesday 26 May 2026. Owner: the billing product manager. On-call: billing, plus customer platform for the document service.** Document reference ZQ09.

This runbook covers one thing: the monthly run that prices every account and produces every statement. It is used by the engineer on call on the night of the run. Meter collection, direct debit collection and the quarterly filing have their own runbooks.

The June run starts at 20:00 on Monday 1 June 2026 and must finish by 08:00 on Tuesday 2 June 2026. Statements reach customers on Wednesday 3 June 2026.

### 8.1 Where the run executes

```{.mermaid caption="Where the monthly billing run executes. Requests pass the content network and the load balancer to the billing service, which feeds the job queue and the document service. Finished documents go to the archive, which also receives data from the meter data store."}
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
held=`(run-admin hold --month "`month" --remaining)
printf 'Held %s accounts from the %s run at %s\n' "`held" "`month" "$(date +%H:%M)" \
  | run-admin note --to contact-centre
```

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

## 10. Billing accuracy and the quarterly filing: requirements and verification

**Version 2.4. Quarter covered: 1 April to 30 June 2026. Owner: the regulatory reporting manager. Filing due Monday 20 July 2026.** Document reference ZQ16.

This sheet is the control document for two obligations. The first is that a statement bills what the meter actually recorded. The second is that the quarterly return reaches the regulator by the due date. Every requirement below names the method that verifies it and the evidence kept for the audit file.

### 10.1 Requirements

```{.mermaid caption="Requirements for statement accuracy. The top requirement is that every statement bills the meter reading for the period. Two functional requirements refine it: a statement built on an estimate says so on page one, and a reissued statement records the reason and the original. A performance requirement asks for the quarterly return to be signed off four days early. Two test suites verify them."}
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

## 11. Exceptions desk register, March 2026

Every account the March run held for a check is listed below with the reason it was held, the day it was cleared and what was done. The desk clears a held account within two working days; the register shows where that slipped. Document reference ZQ17.

| Case | Account | Reason held | Held on | Cleared on | Outcome |
|:-----|:--------|:------------------|:--------|:--------|:--------------------------|
| EX-001 | 63 3547 3512 | Read outside the expected range | 3 March | 4 March | Read confirmed by a photo from the customer, billed on the read |
| EX-002 | 61 9265 2435 | Read outside the expected range | 4 March | 6 March | Read confirmed by a photo from the customer, billed on the read |
| EX-003 | 69 1350 3710 | Negative units on the gas line | 3 March | 4 March | Reading corrected by metering, then billed |
| EX-004 | 33 2836 4172 | Negative units on the gas line | 3 March | 4 March | Reading corrected by metering, then billed |
| EX-005 | 85 7512 9036 | Duplicate supply point on the account | 4 March | 5 March | Second supply point removed by metering, then billed |
| EX-006 | 51 7379 7106 | Account closing in the period | 4 March | 7 March | Moved to the final statement |
| EX-007 | 23 5768 3152 | Account closing in the period | 3 March | 4 March | Moved to the final statement |
| EX-008 | 76 2476 9185 | Tariff change on the statement date | 4 March | 5 March | Billed on the new tariff from the change date |
| EX-009 | 56 8698 2120 | Tariff change on the statement date | 2 March | 3 March | Billed on the new tariff from the change date |
| EX-010 | 37 2972 8892 | Duplicate supply point on the account | 4 March | 7 March | Second supply point removed by metering, then billed |
| EX-011 | 10 2818 6875 | Negative units on the gas line | 3 March | 5 March | Reading corrected by metering, then billed |
| EX-012 | 14 9530 6796 | Account closing in the period | 2 March | 5 March | Moved to the final statement |
| EX-013 | 37 8181 9324 | Read outside the expected range | 3 March | 5 March | Read confirmed by a photo from the customer, billed on the read |
| EX-014 | 35 4481 4121 | Negative units on the gas line | 4 March | 6 March | Reading corrected by metering, then billed |
| EX-015 | 17 2032 3833 | Read outside the expected range | 4 March | 6 March | Read confirmed by a photo from the customer, billed on the read |
| EX-016 | 26 5441 6691 | Tariff change on the statement date | 3 March | 5 March | Billed on the new tariff from the change date |
| EX-017 | 88 3795 5437 | Meter exchange in the period | 2 March | 5 March | Waited for the closing read of the old meter, then billed |
| EX-018 | 72 9181 7137 | Tariff change on the statement date | 4 March | 5 March | Billed on the new tariff from the change date |
| EX-019 | 94 2064 4623 | Account closing in the period | 4 March | 7 March | Moved to the final statement |
| EX-020 | 19 3045 6148 | Read outside the expected range | 4 March | 5 March | Read confirmed by a photo from the customer, billed on the read |
| EX-021 | 32 3600 1266 | Account closing in the period | 2 March | 3 March | Moved to the final statement |
| EX-022 | 24 5252 1949 | Account closing in the period | 3 March | 5 March | Moved to the final statement |
| EX-023 | 46 4633 4034 | Meter exchange in the period | 2 March | 4 March | Waited for the closing read of the old meter, then billed |
| EX-024 | 91 9654 3937 | Read outside the expected range | 2 March | 6 March | Read confirmed by a photo from the customer, billed on the read |
| EX-025 | 74 3968 8453 | Tariff change on the statement date | 3 March | 5 March | Billed on the new tariff from the change date |
| EX-026 | 55 9982 6831 | Read outside the expected range | 2 March | 4 March | Read confirmed by a photo from the customer, billed on the read |
| EX-027 | 34 9204 3106 | Meter exchange in the period | 2 March | 3 March | Waited for the closing read of the old meter, then billed |
| EX-028 | 38 9720 9962 | Read outside the expected range | 2 March | 3 March | Read confirmed by a photo from the customer, billed on the read |
| EX-029 | 62 4801 3445 | Negative units on the gas line | 3 March | 6 March | Reading corrected by metering, then billed |
| EX-030 | 56 9012 7809 | Negative units on the gas line | 3 March | 4 March | Reading corrected by metering, then billed |
| EX-031 | 65 7212 7041 | Meter exchange in the period | 4 March | 7 March | Waited for the closing read of the old meter, then billed |
| EX-032 | 49 3934 4625 | Meter exchange in the period | 2 March | 3 March | Waited for the closing read of the old meter, then billed |
| EX-033 | 50 3054 5729 | Account closing in the period | 2 March | 4 March | Moved to the final statement |
| EX-034 | 76 7210 8380 | Account closing in the period | 4 March | 5 March | Moved to the final statement |
| EX-035 | 21 3473 1255 | Meter exchange in the period | 2 March | 4 March | Waited for the closing read of the old meter, then billed |
| EX-036 | 17 4761 7249 | Account closing in the period | 2 March | 3 March | Moved to the final statement |
| EX-037 | 87 4298 9112 | Duplicate supply point on the account | 4 March | 5 March | Second supply point removed by metering, then billed |
| EX-038 | 76 9157 7506 | Read outside the expected range | 3 March | 4 March | Read confirmed by a photo from the customer, billed on the read |
| EX-039 | 79 5667 4329 | Meter exchange in the period | 3 March | 6 March | Waited for the closing read of the old meter, then billed |
| EX-040 | 86 2786 6219 | Read outside the expected range | 2 March | 6 March | Read confirmed by a photo from the customer, billed on the read |
| EX-041 | 16 9642 5412 | Negative units on the gas line | 2 March | 3 March | Reading corrected by metering, then billed |
| EX-042 | 93 7946 4307 | Read outside the expected range | 4 March | 5 March | Read confirmed by a photo from the customer, billed on the read |
| EX-043 | 90 6163 8270 | Negative units on the gas line | 2 March | 3 March | Reading corrected by metering, then billed |
| EX-044 | 98 3699 4483 | Read outside the expected range | 3 March | 5 March | Read confirmed by a photo from the customer, billed on the read |
| EX-045 | 90 6270 9758 | Meter exchange in the period | 4 March | 6 March | Waited for the closing read of the old meter, then billed |
| EX-046 | 65 6853 9004 | Meter exchange in the period | 2 March | 6 March | Waited for the closing read of the old meter, then billed |
| EX-047 | 88 5126 1531 | Negative units on the gas line | 3 March | 5 March | Reading corrected by metering, then billed |
| EX-048 | 21 6474 2419 | Duplicate supply point on the account | 3 March | 4 March | Second supply point removed by metering, then billed |
| EX-049 | 23 5804 6846 | Duplicate supply point on the account | 2 March | 3 March | Second supply point removed by metering, then billed |
| EX-050 | 20 2168 8862 | Account closing in the period | 3 March | 7 March | Moved to the final statement |
| EX-051 | 77 9160 8673 | Read outside the expected range | 4 March | 5 March | Read confirmed by a photo from the customer, billed on the read |
| EX-052 | 77 1041 4048 | Duplicate supply point on the account | 3 March | 5 March | Second supply point removed by metering, then billed |
| EX-053 | 22 6093 1848 | Negative units on the gas line | 2 March | 5 March | Reading corrected by metering, then billed |
| EX-054 | 80 7096 7094 | Read outside the expected range | 3 March | 4 March | Read confirmed by a photo from the customer, billed on the read |
| EX-055 | 70 6834 5762 | Meter exchange in the period | 3 March | 7 March | Waited for the closing read of the old meter, then billed |
| EX-056 | 61 4043 6015 | Negative units on the gas line | 2 March | 5 March | Reading corrected by metering, then billed |
| EX-057 | 94 7902 1880 | Meter exchange in the period | 4 March | 5 March | Waited for the closing read of the old meter, then billed |
| EX-058 | 73 8384 6428 | Meter exchange in the period | 4 March | 6 March | Waited for the closing read of the old meter, then billed |
| EX-059 | 21 9952 4102 | Read outside the expected range | 2 March | 3 March | Read confirmed by a photo from the customer, billed on the read |
| EX-060 | 20 9025 3319 | Duplicate supply point on the account | 3 March | 4 March | Second supply point removed by metering, then billed |
| EX-061 | 50 2417 2972 | Read outside the expected range | 3 March | 4 March | Read confirmed by a photo from the customer, billed on the read |
| EX-062 | 32 7556 5208 | Tariff change on the statement date | 4 March | 5 March | Billed on the new tariff from the change date |
| EX-063 | 17 8120 2708 | Tariff change on the statement date | 4 March | 5 March | Billed on the new tariff from the change date |
| EX-064 | 34 8394 8565 | Negative units on the gas line | 4 March | 8 March | Reading corrected by metering, then billed |
| EX-065 | 29 3011 2348 | Duplicate supply point on the account | 3 March | 5 March | Second supply point removed by metering, then billed |
| EX-066 | 98 1975 3864 | Tariff change on the statement date | 3 March | 4 March | Billed on the new tariff from the change date |
| EX-067 | 25 6567 2676 | Meter exchange in the period | 4 March | 7 March | Waited for the closing read of the old meter, then billed |
| EX-068 | 56 9046 3998 | Account closing in the period | 3 March | 7 March | Moved to the final statement |
| EX-069 | 38 7238 6870 | Duplicate supply point on the account | 2 March | 4 March | Second supply point removed by metering, then billed |
| EX-070 | 62 8383 4503 | Meter exchange in the period | 3 March | 6 March | Waited for the closing read of the old meter, then billed |
| EX-071 | 65 6700 6936 | Tariff change on the statement date | 3 March | 7 March | Billed on the new tariff from the change date |
| EX-072 | 40 5302 2755 | Read outside the expected range | 4 March | 5 March | Read confirmed by a photo from the customer, billed on the read |
| EX-073 | 14 3227 7535 | Meter exchange in the period | 4 March | 5 March | Waited for the closing read of the old meter, then billed |
| EX-074 | 69 6006 2877 | Account closing in the period | 4 March | 5 March | Moved to the final statement |
| EX-075 | 78 1337 6067 | Account closing in the period | 2 March | 4 March | Moved to the final statement |
| EX-076 | 58 6165 3296 | Account closing in the period | 2 March | 3 March | Moved to the final statement |
| EX-077 | 58 9652 6482 | Account closing in the period | 4 March | 6 March | Moved to the final statement |
| EX-078 | 70 2557 7098 | Read outside the expected range | 3 March | 4 March | Read confirmed by a photo from the customer, billed on the read |
| EX-079 | 21 8526 7848 | Account closing in the period | 4 March | 7 March | Moved to the final statement |
| EX-080 | 91 3089 4240 | Read outside the expected range | 3 March | 5 March | Read confirmed by a photo from the customer, billed on the read |
| EX-081 | 79 5801 2498 | Account closing in the period | 4 March | 5 March | Moved to the final statement |
| EX-082 | 67 4005 5313 | Negative units on the gas line | 3 March | 4 March | Reading corrected by metering, then billed |
| EX-083 | 75 9573 8859 | Tariff change on the statement date | 4 March | 6 March | Billed on the new tariff from the change date |
| EX-084 | 17 7868 8758 | Read outside the expected range | 4 March | 5 March | Read confirmed by a photo from the customer, billed on the read |
| EX-085 | 25 5397 1382 | Negative units on the gas line | 4 March | 6 March | Reading corrected by metering, then billed |
| EX-086 | 51 5579 4744 | Duplicate supply point on the account | 2 March | 3 March | Second supply point removed by metering, then billed |
| EX-087 | 14 2505 9466 | Tariff change on the statement date | 3 March | 5 March | Billed on the new tariff from the change date |
| EX-088 | 68 4874 9867 | Account closing in the period | 2 March | 3 March | Moved to the final statement |
| EX-089 | 83 6226 3990 | Tariff change on the statement date | 4 March | 6 March | Billed on the new tariff from the change date |
| EX-090 | 80 2862 1856 | Negative units on the gas line | 2 March | 6 March | Reading corrected by metering, then billed |

Of the held accounts in the register, most were cleared on the next working day. Accounts held for a meter exchange took longest, because the desk waits for the closing read of the old meter before the statement is built.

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
