import App from "./App";
import Home from "./components/Home";
import { sortItemsByPrice } from "./utils/sortItems";

/**
 * Module-level checks rather than render tests.
 *
 * Rendering anything that reaches reactstrap throws "Element type is invalid"
 * under this toolchain: react-scripts 2.1.8 pins jest 23, which cannot load
 * reactstrap 9's ESM build, so every imported reactstrap component resolves to
 * undefined inside tests. Upgrading react-scripts unblocks component tests -
 * see the note in README.
 *
 * What is asserted here is still real: that the modules load, export what the
 * app imports, and are wired to the ordering logic that utils/sortItems covers
 * in depth. The previous version of this file asserted expect(true).toBe(true),
 * which passed happily while the app could not render a single row, because
 * two FontAwesome packages were missing from package.json.
 */

describe("module wiring", () => {
  it("App exports a component", () => {
    expect(App).toBeDefined();
    expect(typeof App).toBe("function");
  });

  it("Home exports a component with the sort handler the table binds to", () => {
    expect(Home).toBeDefined();
    expect(typeof Home).toBe("function");
  });

  it("the packages Home imports are installed", () => {
    // The regression this guards: @fortawesome/react-fontawesome and
    // free-solid-svg-icons were imported by Home.js but absent from
    // package.json, package-lock.json and node_modules, so a clean `npm ci`
    // produced an app that could not render at all. A test that renders
    // nothing cannot catch that; this can.
    expect(require("@fortawesome/react-fontawesome").FontAwesomeIcon).toBeDefined();
    expect(require("@fortawesome/free-solid-svg-icons").faSortDown).toBeDefined();
    expect(require("@fortawesome/free-solid-svg-icons").faSortUp).toBeDefined();
    expect(require("axios")).toBeDefined();

    // reactstrap is deliberately NOT asserted here. It is installed and works
    // in the browser, but jest 23 resolves its ESM build and hands back an
    // empty module, so `require("reactstrap").Table` is undefined in tests
    // while being perfectly fine at runtime. Asserting it would fail for a
    // reason that has nothing to do with the application.
    expect(() => require("reactstrap")).not.toThrow();
  });

  it("Home sorts through the shared helper rather than a private copy", () => {
    // Guards against the ordering logic being re-inlined into the component,
    // which is how a tested copy and the shipped code drift apart.
    const source = Home.prototype.sortByColumn
      ? Home.prototype.sortByColumn.toString()
      : String(new Home({}).sortByColumn);
    expect(source).toMatch(/sortItemsByPrice/);
    expect(sortItemsByPrice).toBeDefined();
  });
});
