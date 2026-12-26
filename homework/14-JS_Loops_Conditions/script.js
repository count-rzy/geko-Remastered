let numbers = [12, 5, 8, 21, 3, 17, 9, 30, 2, 14];

// Առաջադրանք 1 — Արտածել բոլոր թվերը։
console.log("Առաջադրանք 1");
for (let i = 0; i < numbers.length; i++) {
  console.log(numbers[i]);
}

// Առաջադրանք 2 — Արտածել 10-ից մեծ թվերը։
console.log("Առաջադրանք 2");
for (let i = 0; i < numbers.length; i++) {
  if (numbers[i] > 10) {
    console.log(numbers[i]);
  }
}

// Առաջադրանք 3 — Հաշվել բոլոր թվերի գումարը։
let sum = 0;
for (let i = 0; i < numbers.length; i++) {
  sum += numbers[i];
}
console.log("Առաջադրանք 3:", sum);

// Առաջադրանք 4 — Գտնել ամենափոքր թիվը։
let smallest = numbers[0];
for (let i = 1; i < numbers.length; i++) {
  if (numbers[i] < smallest) {
    smallest = numbers[i];
  }
}
console.log("Առաջադրանք 4:", smallest);

// Առաջադրանք 5 — Հաշվել զույգ թվերի քանակը։
let evenCount = 0;
for (let i = 0; i < numbers.length; i++) {
  if (numbers[i] % 2 === 0) {
    evenCount++;
  }
}
console.log("Առաջադրանք 5:", evenCount);
