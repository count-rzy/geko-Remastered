const ROWS = 6;
const COLUMNS = 8;
const PRICE = 2500;
const occupied = new Set([2, 3, 12, 20, 21, 34, 42]);
const selected = new Set();
const seats = document.querySelector("#seats");
const book = document.querySelector("#book");
const message = document.querySelector("#message");

function render() {
  seats.replaceChildren();
  for (let index = 0; index < ROWS * COLUMNS; index++) {
    const row = Math.floor(index / COLUMNS) + 1;
    const number = index % COLUMNS + 1;
    const button = document.createElement("button");
    button.type = "button";
    button.className = "seat";
    button.dataset.index = index;
    button.textContent = `${row}–${number}`;
    button.disabled = occupied.has(index);
    button.setAttribute("aria-pressed", String(selected.has(index)));
    button.setAttribute("aria-label", `Շարք ${row}, տեղ ${number}${button.disabled ? ", զբաղված" : ""}`);
    seats.append(button);
  }
  document.querySelector("#count").textContent = selected.size;
  document.querySelector("#total").textContent = `${selected.size * PRICE} ֏`;
  book.disabled = selected.size === 0;
}

seats.addEventListener("click", (event) => {
  const button = event.target.closest("button[data-index]");
  if (!button) return;
  const index = Number(button.dataset.index);
  if (occupied.has(index)) return;
  if (selected.has(index)) selected.delete(index);
  else selected.add(index);
  message.textContent = "";
  render();
  seats.querySelector(`[data-index="${index}"]`).focus();
});

book.addEventListener("click", () => {
  if (!selected.size) return;
  const count = selected.size;
  selected.forEach((index) => occupied.add(index));
  selected.clear();
  render();
  message.textContent = `Ամրագրված է ${count} տեղ։ Ընդհանուր՝ ${count * PRICE} ֏։`;
});

render();
