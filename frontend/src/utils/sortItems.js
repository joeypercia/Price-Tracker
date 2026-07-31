/**
 * Price parsing and ordering for the results table.
 *
 * Extracted from Home.sortByColumn so it can be tested without rendering the
 * component. The rendering path currently cannot be tested at all: react-scripts
 * 2.1.8 ships jest 23, which cannot load reactstrap 9's ESM build, so every
 * reactstrap element resolves to undefined inside the test environment. That is
 * a toolchain problem, not a reason to leave the logic uncovered.
 */

/**
 * Turn a retailer's display price into a number.
 *
 * Prices arrive as whatever the retailer printed - "$1,299.99", "USD 45.00",
 * "n/a". Comparing those as strings puts "$9.99" above "$1,299.99", because "9"
 * sorts after "1". Everything that is not a digit, a dot, or a leading minus is
 * stripped before parsing.
 *
 * @returns {number|null} null when there is no parsable number at all.
 */
export function parsePrice(price) {
  if (price === null || price === undefined) return null;

  const cleaned = String(price).replace(/[^\d.-]/g, "");
  if (cleaned === "" || cleaned === "-" || cleaned === ".") return null;

  const value = parseFloat(cleaned);
  return Number.isNaN(value) ? null : value;
}

/** An item is priced when its price string yields a number. */
export function isPriced(item) {
  return parsePrice(item && item.price) !== null;
}

/**
 * Sort by price, ascending or descending, with unpriced items pinned last.
 *
 * The pinning is the part that matters. An item with no price is not a cheap
 * item, it is an unknown one - letting it sort to the top would have the app
 * report "n/a" as the best deal available. It stays at the end in BOTH
 * directions, which is why it cannot simply be given -Infinity and sorted
 * normally.
 *
 * Returns a new array; the input is not mutated.
 */
export function sortItemsByPrice(items, direction = "asc") {
  const list = Array.isArray(items) ? items.slice() : [];
  const sign = direction === "desc" ? -1 : 1;

  const priced = list.filter(isPriced);
  const unpriced = list.filter((item) => !isPriced(item));

  priced.sort((a, b) => (parsePrice(a.price) - parsePrice(b.price)) * sign);

  return priced.concat(unpriced);
}

/** Flip asc/desc when the same column is clicked again, else start ascending. */
export function nextDirection(currentColumn, clickedColumn, currentDirection) {
  if (currentColumn !== clickedColumn) return "asc";
  return currentDirection === "asc" ? "desc" : "asc";
}
