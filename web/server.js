// Deliberately vulnerable Express app. Test data for security scanners. Do not deploy.
const express = require("express");

const app = express();

app.get("/calc", (req, res) => {
  const result = eval(req.query.expression); // C11
  res.json({ result });
});

app.get("/go", (req, res) => {
  res.redirect(req.query.next); // C12
});

app.get("/reset", (req, res) => {
  const passwordResetToken = Math.random().toString(36).slice(2); // C13
  res.json({ passwordResetToken });
});

app.listen(3000, "127.0.0.1");
