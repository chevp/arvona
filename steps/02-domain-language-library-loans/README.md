# 02 - Domain language: library loans

**Step 2 of 10** · previous: [01 - Business first](../01-business-first-parking-fees/) · next: [03 - Invariants: event tickets](../03-invariants-event-tickets/)

| Concept | Project | Stack |
|---|---|---|
| The code speaks the language of the business | Loan desk of a city library | Java 21 |

## The idea

A coding agent names things the way most code on the internet names them.
In a library that means `User`, `Book`, `Reservation`, `extendLoan()`. Each
of these is a small translation between what the librarians say and what the
code says - and every translation is a place where meaning gets lost. Is a
"book" the novel *Stiller* or the copy with barcode 0042? A hold is placed on
the first and fulfilled with the second; code that calls both "book" cannot
say that.

So the world gets a **glossary**: the terms the business uses, what they
mean, the one name each has in code, and the names it must never have.

```
world/
  AGENTS.md                    + rule: speak the domain language
  project.json
  business/requirements.md
  domain/glossary.md           NEW - Term | Meaning | In code | Avoid
src/library/                   Member, Title, Copy, Loan, Hold, Library
tests/LibraryTest.java         plain Java, one test per requirement
TRACE.md                       requirement -> domain terms -> code -> test
```

`world-check` reads the "Avoid" column and splits every identifier in the
code into words (`placeReservation` -> `place`, `reservation`), so a
forbidden word is found even inside a longer name.

## What the agent did

A typical first attempt without the glossary has classes `User`, `Book` and
`Reservation` and a method `extendLoan`. With the glossary in the world, the
same one-line prompt (*"Implement world/business/requirements.md"*) gives:

| The agent read | and therefore |
|---|---|
| Title vs. Copy, and why "book" is avoided | two classes; `placeHold` takes a `Title`, `giveBack` takes a `Copy` |
| Hold, avoid "reservation" | `Hold`, `placeHold`, `keptForHold` |
| Renewal, avoid "extension" | `renew()`, `MAX_RENEWALS` |
| AGENTS.md rule 3: unknown concept = question | did not invent a "waiting list" class; the glossary already had Hold |

The librarians can read `Library.java` and recognise their desk. That is the
real deliverable; the Java is how it is delivered.

## Try it

From this folder (JDK 21 and Node 24):

```
node ../../tools/world-check.mjs .
```

```
world-check  library-loans  (Java 21)
PASS requirements   4 requirements, each needs a test that names it
PASS glossary       7 terms of the domain language
PASS tests          javac -d out @sources.txt && java -cp out LibraryTest
maturity L1 required  -  next: invariants, each protected by a test
```

**Break it.** In `Library.java`, rename `placeHold` to `placeReservation`:

```
FAIL glossary       7 terms of the domain language
     - src/library/Library.java says "placeReservation" - the domain says "Hold" (in code: Hold)
```

**Give your agent a change.** Ask it: *"Members should pay a fine when they
bring a copy back late."* The glossary has no word for that. A good agent
stops and asks what the librarians call it (a "fee"? a "charge"? a
"Mahngebühr"?) and adds the term to `glossary.md` before writing code -
that is AGENTS.md rule 3.

## Changed since step 01

| | World |
|---|---|
| new | `domain/glossary.md` - the domain language, with words to avoid |
| changed | `AGENTS.md` - rules 2 and 3: use the glossary; ask before inventing a term |
| new | `TRACE.md` gets a "Domain terms" column |

## What is still missing

The glossary names things, but it does not say what must *always* be true
about them. The next project has rules that no sequence of actions may ever
break.
