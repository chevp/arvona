# Glossary - the language of the library

Agreed with the librarians on 2026-04-14. The code uses the words in the
"In code" column and never the words in the "Avoid" column.

| Term | Meaning | In code | Avoid |
|---|---|---|---|
| **Member** | a person with a library card | `Member` | user, customer, borrower |
| **Title** | a work in the catalogue, e.g. one novel | `Title` | book |
| **Copy** | one physical exemplar of a title; a title has many copies | `Copy` | item, book, exemplar |
| **Loan** | a copy lent to a member until its due date | `Loan` | rental, borrowing |
| **Due date** | the last day of a loan | `dueDate` | deadline, expiry |
| **Renewal** | moving the due date of a loan one period further | `renew` | extension, extend |
| **Hold** | a member waiting for any copy of a title | `Hold` | reservation, reserve, booking |

Why "Title" and "Copy" and never "book": a member places a hold on a
*title* ("any copy of *Stiller*"), but borrows and returns a *copy* (the
one with barcode 0042). "Book" means either, so it means nothing.
