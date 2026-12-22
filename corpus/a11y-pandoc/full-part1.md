---
title: "Ardleigh Grid operations handbook, March 2026"
lang: en-GB
language: en-GB
---

# Ardleigh Grid operations handbook, March 2026

This handbook collects the documents that the operations, billing, metering and customer teams of Ardleigh Grid used in March 2026: the monthly report, a customer statement, the procedures behind both, the regional fitting log and the notices sent to customers who read another language. Document reference ZQ01-START. It is written once in Markdown and read both on screen and as a printed copy.

The picture below is the shape of every month: readings come in, statements go out, and the exceptions desk catches what does not fit.

```{.mermaid caption="Monthly statement run. Meter reads go to a check for the period. With a read the statement is built; without one the read is estimated from the profile first. Statements are issued on the 3rd; some are held for a check at the exceptions desk."}
flowchart LR
  reads[(Meter data store)] --> check{NodeKestrel: read for the period}
  check -->|yes| bill[Build the statement]
  check -->|no| est[Estimate from the profile]
  est --> bill
  bill --> issue([Statements issued on the 3rd])
  bill -.->|held for a check| hold[Exceptions desk]
```

Every statement is priced the same way. For a supply with units $u$ at unit rate $r$, a standing charge $s$ for each of $d$ days and tax at rate $t$, the charge for the period is

$$ C = (1 + t)\left( u \cdot r + d \cdot s \right) $$

[TOC]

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

$$ \frac{128 \times 1.02264 \times 39.4}{3.6} = 1432.6 $$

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

## 3. When a customer switches away: the contact centre procedure

This is the procedure an adviser follows when a customer, or the customer's new supplier, tells us that the supply is moving. It covers domestic accounts on *Ardleigh Flex* and *Ardleigh Fixed 24*. Business accounts follow the separate business procedure. Document reference ZQ04.

Read the whole path before you speak to the customer. The two points where a switch can be stopped are the meter check and the debt check, and both have to be explained in plain words on the call.

### 3.1 The path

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

## 5. Domestic account structure: contact centre briefing

**Version 3.1. Effective Monday 8 June 2026. Owner: the billing product manager.** Document reference ZQ06.

This briefing replaces version 3.0. It is the one page an adviser keeps open while taking a call about a domestic account. It shows what sits under a single account, so the adviser knows which part of the account the caller is asking about before opening any system.

Business accounts are out of scope here. They are covered by the separate briefing for *Ardleigh Business Direct*.

### 5.1 The account at a glance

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
