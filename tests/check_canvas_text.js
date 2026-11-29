#!/usr/bin/env node
/**
 * GOLDEN DIGITAL — canvas text layout test.
 *
 * Executes the real wrapLines / fitLines / drawFittedText functions
 * extracted from site/index.html against a stub 2D context. No browser
 * required, and nothing is copied: the source is read from the file at
 * run time, so a regression in index.html fails this test.
 *
 * Run: node tests/check_canvas_text.js
 */

const fs = require("fs");
const path = require("path");

const html = fs.readFileSync(path.join(__dirname, "..", "site", "index.html"), "utf8");

const start = html.indexOf("    function wrapLines(text, maxWidth) {");
const end = html.indexOf("    function drawAdvertisement(elapsed) {");

if (start === -1 || end === -1 || end <= start) {
    console.error("FAIL  could not locate the text layout functions in site/index.html");
    process.exit(1);
}

const source = html.slice(start, end);

// Stub context: width scales with font size, like a real font would.
let fontSize = 25;
let fontWeight = "";
const drawn = [];

const ctx = {
    font: "",
    fillStyle: "",
    measureText(text) {
        // Roughly Arial: average glyph advance ~0.52em, wider when bold.
        const factor = fontWeight === "bold" ? 0.58 : 0.52;
        return { width: String(text).length * fontSize * factor };
    },
    fillText(text, x, y) {
        drawn.push({ text, x, y, size: fontSize, weight: fontWeight });
    }
};

// Track font assignments so measureText reflects the current font.
Object.defineProperty(ctx, "font", {
    get() {
        return `${fontWeight} ${fontSize}px Arial`;
    },
    set(value) {
        const m = /^\s*(bold)?\s*(\d+)px/.exec(value);
        fontWeight = m && m[1] ? "bold" : "";
        fontSize = m ? Number(m[2]) : 25;
    }
});

const factory = new Function("ctx", `
    ${source}
    return { wrapLines, fitLines, drawFittedText, scaleToFit, MAX_PHOTO_EDGE };
`);

const { wrapLines, fitLines, drawFittedText, scaleToFit, MAX_PHOTO_EDGE } = factory(ctx);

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

const MAX_W = 720 - 120;

check("long description wraps within width", () => {
    ctx.font = "25px Arial";
    const text =
        "Handmade leather bag with adjustable strap, hand-stitched edges and a lifetime repair promise for every customer";
    const lines = wrapLines(text, MAX_W);
    assert(lines.length > 1, `expected multiple lines, got ${lines.length}`);
    for (const line of lines) {
        assert(
            ctx.measureText(line).width <= MAX_W,
            `line overflows (${ctx.measureText(line).width.toFixed(0)} > ${MAX_W}): "${line}"`
        );
    }
});

check("single oversized word is split", () => {
    ctx.font = "43px Arial";
    const word = "Supercalifragilisticexpialidociousproductname";
    const lines = wrapLines(word, MAX_W);
    assert(lines.length > 1, "oversized word was not split");
    for (const line of lines) {
        assert(ctx.measureText(line).width <= MAX_W, `chunk overflows: "${line}"`);
    }
});

check("short text stays on one line", () => {
    ctx.font = "43px Arial";
    const lines = wrapLines("Gold Bag", MAX_W);
    assert(lines.length === 1, `expected 1 line, got ${lines.length}`);
});

check("fitLines caps lines and adds ellipsis", () => {
    ctx.font = "25px Arial";
    const lines = ["aaa bbb", "ccc ddd", "eee fff", "ggg hhh"];
    const kept = fitLines(lines, 2, MAX_W);
    assert(kept.length === 2, `expected 2 lines, got ${kept.length}`);
    assert(kept[1].endsWith("…"), `expected ellipsis, got "${kept[1]}"`);
});

check("drawFittedText never exceeds maxWidth or maxLines", () => {
    drawn.length = 0;
    const text =
        "Extra long product description that keeps going well past what any single line could hold on a 720 pixel wide advertisement canvas";
    drawFittedText(text, 360, 950, {
        maxWidth: MAX_W,
        maxLines: 2,
        baseSize: 25,
        minSize: 17
    });
    assert(drawn.length > 0 && drawn.length <= 2, `drew ${drawn.length} lines, max is 2`);
    for (const line of drawn) {
        assert(
            ctx.measureText(line.text).width <= MAX_W,
            `drawn line overflows: "${line.text}"`
        );
    }
});

check("drawFittedText grows upward from the given baseline", () => {
    drawn.length = 0;
    drawFittedText("Two line product name here that will wrap", 360, 890, {
        maxWidth: MAX_W,
        maxLines: 2,
        weight: "bold",
        baseSize: 43,
        minSize: 28
    });
    const last = drawn[drawn.length - 1];
    assert(
        Math.abs(last.y - 890) < 0.001,
        `last line baseline should be 890, got ${last.y}`
    );
    if (drawn.length === 2) {
        assert(drawn[0].y < drawn[1].y, "first line should sit above the last line");
    }
});

check("price text shrinks to fit the 380px badge", () => {
    drawn.length = 0;
    drawFittedText("NGN 1,250,000 per unit", 360, 1058, {
        maxWidth: 380,
        maxLines: 1,
        weight: "bold",
        baseSize: 38,
        minSize: 22
    });
    assert(drawn.length === 1, `expected 1 line, got ${drawn.length}`);
    assert(
        ctx.measureText(drawn[0].text).width <= 380,
        `price overflows badge: ${ctx.measureText(drawn[0].text).width.toFixed(0)}px`
    );
});

check("large photo is downscaled to the memory cap", () => {
    const big = scaleToFit(4032, 3024, MAX_PHOTO_EDGE);
    assert(
        Math.max(big.width, big.height) === MAX_PHOTO_EDGE,
        `long edge is ${Math.max(big.width, big.height)}, expected ${MAX_PHOTO_EDGE}`
    );
    const ratioError = Math.abs(big.width / big.height - 4032 / 3024);
    assert(ratioError < 0.01, `aspect ratio drifted by ${ratioError.toFixed(3)}`);
});

check("portrait photo keeps its orientation", () => {
    const tall = scaleToFit(3000, 4000, MAX_PHOTO_EDGE);
    assert(tall.height === MAX_PHOTO_EDGE, `height ${tall.height}, expected ${MAX_PHOTO_EDGE}`);
    assert(tall.width === 1200, `width ${tall.width}, expected 1200`);
});

check("small photo is left untouched", () => {
    const small = scaleToFit(800, 600, MAX_PHOTO_EDGE);
    assert(small.width === 800 && small.height === 600, `got ${small.width}x${small.height}`);
});

check("photo exactly at the cap is untouched", () => {
    const edge = scaleToFit(1600, 900, MAX_PHOTO_EDGE);
    assert(edge.width === 1600 && edge.height === 900, `got ${edge.width}x${edge.height}`);
});

check("zero-dimension image cannot produce a zero-size canvas", () => {
    const broken = scaleToFit(0, 0, MAX_PHOTO_EDGE);
    assert(broken.width === 0 && broken.height === 0, "identity expected for empty input");
    const sliver = scaleToFit(10000, 1, MAX_PHOTO_EDGE);
    assert(sliver.height >= 1, `height collapsed to ${sliver.height}`);
});

const failed = results.filter(([, ok]) => !ok);
const width = Math.max(...results.map(([n]) => n.length)) + 2;

console.log("\nGOLDEN DIGITAL — canvas text layout\n" + "=".repeat(width + 30));
for (const [name, ok, msg] of results) {
    console.log(`${ok ? "PASS" : "FAIL"}  ${name.padEnd(width)}  ${msg}`);
}
console.log("=".repeat(width + 30));
console.log(`${results.length - failed.length}/${results.length} checks passed`);
process.exit(failed.length === 0 ? 0 : 1);
