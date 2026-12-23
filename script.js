const fs = require("fs");
const n = Number(fs.readFileSync(0, "utf8").trim());

if (n >= 2) {
    console.log("Yes");
} else {
    console.log("No");
}