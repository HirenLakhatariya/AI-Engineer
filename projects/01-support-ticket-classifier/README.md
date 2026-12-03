## About the project

This Python project classifies support messages into categories such as
`billing`, `order`, and `technical`. It looks for predefined keywords in the
message and returns the first matching category. If it finds no match, it
returns `unknown`.

## Known limitations

- **Misspellings can cause missed matches.** `What is dilivery time?` returns
  `unknown` because the keyword is `delivery`. With the correct spelling,
  the message returns `order`.
- **Partial matches can cause incorrect results.** A message containing
  `disorder` can return `order` because `order` appears inside `disorder`.