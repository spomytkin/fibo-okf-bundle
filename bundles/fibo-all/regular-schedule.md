---
type: "Ontology Class"
title: "regular schedule"
description: "schedule whose time intervals recur regularly"
resource: "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/RegularSchedule"
tags:
  - "fibo"
  - "fnd"
  - "datesandtimes"
sources:
  - id: "fibo-master-2026-12-06"
    resource: "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates"
    title: "FIBO FND DatesAndTimes — FinancialDates (master-2026-12-06)"
generated:
  by: "fibo-okf-compiler/0.2.0"
  at: "2026-12-13T12:00:00Z"
verified:
  - by: process:owl-consistency-check
    at: "2026-12-13T12:00:00Z"
status: stable
stale_after: "2027-03-31"
x-fibo-release: "master-2026-12-06"
x-fibo-release-commit: "33a92cd34285d532c158da97bb42add089f135d3"
x-fibo-mapping-state: exact
x-fibo-subclass-of:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/Schedule"
  - "https://www.omg.org/spec/Commons/Collections/StructuredCollection"
x-fibo-restrictions:
  - "hasAnchorDate min 0 AnchorDate"
  - "hasCount exactly 1 positiveInteger"
  - "hasFinalStub min 0 ScheduleStub"
  - "hasInitialStub min 0 ScheduleStub"
  - "hasRecurrenceInterval some RecurrenceInterval"
  - "hasStartDate some (CalculatedDate or ExplicitDate)"
x-fibo-filler-iris:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/AnchorDate"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/CalculatedDate"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/RecurrenceInterval"
  - "https://spec.edmcouncil.org/fibo/ontology/FND/DatesAndTimes/FinancialDates/ScheduleStub"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/ExplicitDate"
x-fibo-imports:
  - "https://spec.edmcouncil.org/fibo/ontology/FND/Utilities/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/AnnotationVocabulary/"
  - "https://www.omg.org/spec/Commons/Collections/"
  - "https://www.omg.org/spec/Commons/DatesAndTimes/"
---

schedule whose time intervals recur regularly

A RegularSchedule is a Schedule defined as a set of Dates that start on a recurrence start date and repeat after each recurrence interval. The size of this set is defined by a count.

The 'initial ScheduleStub' associated with a RegularSchedule identifies any special treatment applied before the recurrence start date. Similarly, a 'final ScheduleStub' identifies any special handling at the end of the recurrences. For example, a mortgage loan that is due each calendar month may have an initial payment due before the first calendar month, or a final payment due after the last monthly payment.

## FIBO relations

Subclass of:

- [Schedule](schedule.md)
- [https://www.omg.org/spec/Commons/Collections/StructuredCollection](https://www.omg.org/spec/Commons/Collections/StructuredCollection)

Restrictions:

- hasAnchorDate min 0 AnchorDate
- hasCount exactly 1 positiveInteger
- hasFinalStub min 0 ScheduleStub
- hasInitialStub min 0 ScheduleStub
- hasRecurrenceInterval some RecurrenceInterval
- hasStartDate some (CalculatedDate or ExplicitDate)

Related concepts in this bundle:

- [AnchorDate](anchor-date.md)
- [CalculatedDate](calculated-date.md)
- [RecurrenceInterval](recurrence-interval.md)
- [ScheduleStub](schedule-stub.md)

Typed relations are also carried in the frontmatter (`x-fibo-subclass-of`, `x-fibo-restrictions`, `x-fibo-filler-iris`); the links above are the human-readable graph.
