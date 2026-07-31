import {
  parsePrice,
  isPriced,
  sortItemsByPrice,
  nextDirection,
} from "./sortItems";

const item = (name, price) => ({ name, price });
const names = (items) => items.map((i) => i.name);

describe("parsePrice", () => {
  it("reads a plain decimal", () => {
    expect(parsePrice("19.99")).toBe(19.99);
  });

  it("strips currency symbols and thousands separators", () => {
    expect(parsePrice("$1,299.99")).toBe(1299.99);
    expect(parsePrice("USD 45.00")).toBe(45);
    expect(parsePrice("£8.50")).toBe(8.5);
  });

  it("returns null for prices that contain no number", () => {
    expect(parsePrice("n/a")).toBeNull();
    expect(parsePrice("")).toBeNull();
    expect(parsePrice("Currently unavailable")).toBeNull();
  });

  it("returns null rather than throwing on missing values", () => {
    expect(parsePrice(null)).toBeNull();
    expect(parsePrice(undefined)).toBeNull();
  });

  // The regression this whole module exists for: string ordering puts "$9.99"
  // above "$1,299.99", because "9" sorts after "1".
  it("compares numerically, not lexically", () => {
    expect(parsePrice("$9.99")).toBeLessThan(parsePrice("$1,299.99"));
  });
});

describe("isPriced", () => {
  it("is true only when a number can be read", () => {
    expect(isPriced(item("a", "$5.00"))).toBe(true);
    expect(isPriced(item("b", "n/a"))).toBe(false);
    expect(isPriced(undefined)).toBe(false);
  });
});

describe("sortItemsByPrice", () => {
  const catalogue = [
    item("Pricey", "$1,299.99"),
    item("Cheap", "$9.99"),
    item("Middle", "$150.00"),
  ];

  it("orders ascending by default", () => {
    expect(names(sortItemsByPrice(catalogue))).toEqual([
      "Cheap",
      "Middle",
      "Pricey",
    ]);
  });

  it("orders descending when asked", () => {
    expect(names(sortItemsByPrice(catalogue, "desc"))).toEqual([
      "Pricey",
      "Middle",
      "Cheap",
    ]);
  });

  // An unpriced row is unknown, not cheap. If it could reach the top slot the
  // app would present "n/a" as the best deal on the page.
  it("pins unpriced items last in ascending order", () => {
    const withUnknown = [item("Unknown", "n/a")].concat(catalogue);
    expect(names(sortItemsByPrice(withUnknown, "asc"))).toEqual([
      "Cheap",
      "Middle",
      "Pricey",
      "Unknown",
    ]);
  });

  it("pins unpriced items last in descending order too", () => {
    const withUnknown = [item("Unknown", "n/a")].concat(catalogue);
    expect(names(sortItemsByPrice(withUnknown, "desc"))).toEqual([
      "Pricey",
      "Middle",
      "Cheap",
      "Unknown",
    ]);
  });

  it("keeps every row - sorting must not drop the unpriced ones", () => {
    const withUnknown = catalogue.concat([
      item("UnknownA", "n/a"),
      item("UnknownB", ""),
    ]);
    expect(sortItemsByPrice(withUnknown)).toHaveLength(5);
  });

  it("does not mutate the array it was given", () => {
    const original = catalogue.slice();
    sortItemsByPrice(original, "desc");
    expect(names(original)).toEqual(["Pricey", "Cheap", "Middle"]);
  });

  it("handles empty and missing input", () => {
    expect(sortItemsByPrice([])).toEqual([]);
    expect(sortItemsByPrice(undefined)).toEqual([]);
  });

  it("treats equal prices as ties without reordering them arbitrarily", () => {
    const tied = [item("First", "$5.00"), item("Second", "$5.00")];
    expect(names(sortItemsByPrice(tied))).toEqual(["First", "Second"]);
  });
});

describe("nextDirection", () => {
  it("starts ascending on a newly clicked column", () => {
    expect(nextDirection("name", "price", "desc")).toBe("asc");
  });

  it("flips when the same column is clicked again", () => {
    expect(nextDirection("price", "price", "asc")).toBe("desc");
    expect(nextDirection("price", "price", "desc")).toBe("asc");
  });
});
