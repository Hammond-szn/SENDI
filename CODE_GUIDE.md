# Sendi Mobile Money Demo

`MAIN.PY` is a single-file Tkinter app. It uses only local sample data and does
not make real payments.

## Run

```text
python MAIN.PY
```

## Main parts

- `SendiApp`: creates the window and stores the demo balance and transactions.
- `build_layout`: creates the sidebar, header, and page area.
- `show_page`: clears the page area and opens one of four pages.
- `show_overview`, `show_transactions`, `show_recipients`, `show_settings`: build
  the screens.
- `transaction_list`: displays transaction rows.
- `open_transaction`: opens a simple form for adding, sending, or paying.
- `record_transaction`: updates the demo balance and adds a transaction.

Shared `frame`, `label`, `card`, and `button` methods keep the visual code short
and consistent.

## Demo behavior

The app starts with a balance of $2,480.50 and five sample transactions.
Adding money increases the balance. Sending money or paying a bill decreases it.
The eye button hides or shows the balance.
