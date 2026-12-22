---
title: "Ardleigh Grid diagrams"
lang: en-GB
language: en-GB
---

# Ardleigh Grid diagrams

Every diagram of the handbook, in order. Reference ZQ20-MERMAID.

## Overview

```{.mermaid caption="Monthly statement run. Meter reads go to a check for the period. With a read the statement is built; without one the read is estimated from the profile first. Statements are issued on the 3rd; some are held for a check at the exceptions desk."}
flowchart LR
  reads[(Meter data store)] --> check{NodeKestrel: read for the period}
  check -->|yes| bill[Build the statement]
  check -->|no| est[Estimate from the profile]
  est --> bill
  bill --> issue([Statements issued on the 3rd])
  bill -.->|held for a check| hold[Exceptions desk]
```

## 3. When a customer switches away: the contact centre procedure

```{.mermaid caption="Handling a switch request. The account and meter are checked against the national record, and mismatches go back to metering. A request inside the 14-day cooling-off window waits until day 15. A balance over 500 pounds and older than 28 days raises an objection, withdrawn if the customer agrees a payment plan, otherwise the switch stops. Every switch that goes ahead asks for a closing read and ends with a final statement within six weeks."}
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

## 4. Operations note: collecting the monthly direct debit

```{.mermaid caption="Direct debit collection on 17 March. Billing sends the collection file to Payments, which presents it to the bank and returns a run reference. Billing asks for the run status every working day. A paid account is marked paid and the receipt appears on the next statement; a returned payment is posted to the account and the customer is told of a second attempt on 31 March."}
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

## 5. Domestic account structure: contact centre briefing

```{.mermaid caption="What a domestic account holds. A domestic account has four branches: the supply point (meter, address, connection date, read method), billing (the Fixed 24 and Flex tariffs and the statement history), payment (direct debit, card on the portal, balance carried forward) and contact (portal login, statements by email, complaints, engineer visits)."}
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

## 6. Smart meter rollout: programme status for the board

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

## 7. ADR 17: one document service for statements, contracts and filings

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

## 8. Runbook: the monthly billing run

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

## 10. Billing accuracy and the quarterly filing: requirements and verification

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
