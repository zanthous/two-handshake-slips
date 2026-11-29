// Independently check a single population by trying both possible last rooms.
"use strict";

function split(total, product) {
  const discriminant = total * total - 4 * product;
  if (discriminant < 0) return null;
  const root = Math.floor(Math.sqrt(discriminant));
  if (root * root !== discriminant || (total - root) % 2 !== 0) return null;
  const smaller = (total - root) / 2;
  return smaller > 0 ? [smaller, total - smaller] : null;
}

function witness(n) {
  // Last room c forces the last slip to read c(n-c). In the OTHER
  // history that is the product of two rooms whose total is n-w.
  for (let c = 1; c <= n - 2; c++) {
    const firstProduct = c * (n - c);
    for (let w = c + 1; w <= n - 2; w++) {
      const secondProduct = w * (n - w);
      if (firstProduct === secondProduct) continue;
      const first = split(n - c, secondProduct);
      if (!first) continue;
      const second = split(n - w, firstProduct);
      if (second) return [[...first, c], [...second, w]];
    }
  }
  return null;
}

const requested = process.argv.slice(2).map(Number);
for (const n of requested.length ? requested : [18, 37, 6971, 13990, 13991, 13992]) {
  if (!Number.isInteger(n) || n < 3 || n > 1000000)
    throw new Error("Choose a population between 3 and 1,000,000.");
  console.log(n, JSON.stringify(witness(n)));
}
