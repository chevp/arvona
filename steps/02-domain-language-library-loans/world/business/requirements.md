# Library loans - Stadtbibliothek

The library replaces its desk software. Librarians, members and the code
must mean the same thing by the same word; the old system called a hold a
"reservation" in one screen and a "booking" in another, and nobody could say
whether they were the same.

## REQ-1: A member has at most 5 loans at a time

- Given a member has 5 loans
- When the member wants to borrow another copy
- Then the loan is refused

## REQ-2: A loan is due 28 days after it starts

- Given a member borrows a copy on a day
- Then the due date is 28 days later

## REQ-3: A loan can be renewed twice, unless a hold waits

- Given a loan
- When the member renews it
- Then the due date moves 28 days further
- And a loan is renewed at most twice
- And it is not renewed while a hold waits on its title

## REQ-4: A returned copy goes to the oldest hold

- Given holds wait on a title
- When a copy of that title is returned
- Then the copy is kept for the member with the oldest hold
- And it is not lent to anybody else
