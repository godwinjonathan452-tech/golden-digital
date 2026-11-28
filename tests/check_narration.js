#!/usr/bin/env node
/**
 * GOLDEN DIGITAL — narrative text test.
 *
 * Executes the real asSentence() helper from site/app.js against a stub
 * document, proving the Creative Director narration separates sentences
 * correctly when the user's description has no closing punctuation.
 *
 * Run: node tests/check_narration.js
 */

const fs = require("fs");
const path = require("path");

const source = fs.readFileSync(path.join(__dirname, "..", "site", "app.js"), "utf8");

const stubDocument = {
    addEventListener() {},
    getElementById() {
        return null;
    },
    querySelectorAll() {
        return [];
    }
};

let asSentence;
try {
    const factory = new Function("document", `${source}\nreturn asSentence;`);
    asSentence = factory(stubDocument);
} catch (err) {
    console.error(`FAIL  could not load app.js: ${err.message}`);
    process.exit(1);
}

const results = [];
function check(name, fn) {
    try {
        fn();
        results.push([name, true, ""]);
    } catch (err) {
        results.push([name, false, err.message]);
    }
}
function assert(condition, message) {
    if (!condition) throw new Error(message);
}

check("adds a full stop when missing", () => {
    assert(asSentence("Handmade leather bags") === "Handmade leather bags.", `got "${asSentence("Handmade leather bags")}"`);
});

check("keeps an existing full stop", () => {
    assert(asSentence("Handmade leather bags.") === "Handmade leather bags.", `got "${asSentence("Handmade leather bags.")}"`);
});

check("keeps a question mark", () => {
    assert(asSentence("Ready to grow?") === "Ready to grow?", `got "${asSentence("Ready to grow?")}"`);
});

check("keeps an exclamation mark", () => {
    assert(asSentence("Amazing offer!") === "Amazing offer!", `got "${asSentence("Amazing offer!")}"`);
});

check("trims surrounding whitespace", () => {
    assert(asSentence("   spacey text   ") === "spacey text.", `got "${asSentence("   spacey text   ")}"`);
});

check("returns empty string for empty input", () => {
    assert(asSentence("") === "", `got "${asSentence("")}"`);
    assert(asSentence("   ") === "", `got "${asSentence("   ")}"`);
});

check("no sentence runs into the next one", () => {
    const name = "Golden Leather Bag";
    const description = "Hand-stitched leather bag with a lifetime repair promise";
    const narration =
        "Looking for something special? Meet " + asSentence(name) + " " +
        asSentence(description) + " " +
        "Discover the difference today.";
    assert(
        !/customer\s+Discover/.test(narration),
        "sentences are still running together"
    );
    assert(
        /promise\.\s+Discover/.test(narration),
        `expected ". Discover" boundary, got: ${narration}`
    );
});

const failed = results.filter(([, ok]) => !ok);
const width = Math.max(...results.map(([n]) => n.length)) + 2;

console.log("\nGOLDEN DIGITAL — narration text\n" + "=".repeat(width + 30));
for (const [name, ok, msg] of results) {
    console.log(`${ok ? "PASS" : "FAIL"}  ${name.padEnd(width)}  ${msg}`);
}
console.log("=".repeat(width + 30));
console.log(`${results.length - failed.length}/${results.length} checks passed`);
process.exit(failed.length === 0 ? 0 : 1);
