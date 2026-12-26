const transactions = [
  { id: "T001", info: "  apple.com/bill  ", amount: "1200.50 USD", date: "2023-10-01" },
  { id: "T002", info: "Sberbank Transfer", amount: "5000.00 RUB", date: "2023-10-01" },
  { id: "T003", info: "APPLE.COM/BILL", amount: "1200.50 USD", date: "2023-10-01" },
  { id: "T004", info: " Netflix Subscription ", amount: "15.99 USD", date: "2023-10-02" },
  { id: "T005", info: "Amazon Web Services", amount: "450.00 USD", date: "2023-10-03" },
  { id: "T006", info: "Apple.com/bill", amount: "30.00 USD", date: "2023-10-04" },
];

// 1. Նորմալացում՝ առանց սկզբնական զանգվածը փոխելու։
const normalized = transactions.map((transaction) => {
  const [value, currency] = transaction.amount.trim().split(/\s+/);
  return {
    ...transaction,
    info: transaction.info.trim().toLowerCase(),
    amount: { value: parseFloat(value), currency: currency.toUpperCase() },
  };
});

// 2. Համեմատում ենք info, գումարը (ներառյալ արժույթը) և date-ը։
const unique = normalized.filter((transaction, index, array) =>
  index === array.findIndex((other) =>
    other.info === transaction.info &&
    other.amount.value === transaction.amount.value &&
    other.amount.currency === transaction.amount.currency &&
    other.date === transaction.date
  )
);

// 3. RUB → USD. Փոխարժեքը տրված է առաջադրանքում՝ 1 USD = 90 RUB։
const converted = unique.map((transaction) => ({
  ...transaction,
  amount: transaction.amount.currency === "RUB"
    ? { value: Number((transaction.amount.value / 90).toFixed(2)), currency: "USD" }
    : { ...transaction.amount },
}));

// 4. Խմբավորում ըստ ընկերության։
const grouped = converted.reduce((groups, transaction) => {
  if (!groups[transaction.info]) groups[transaction.info] = [];
  groups[transaction.info].push(transaction);
  return groups;
}, Object.create(null));

// 5. Գումարում ենք ցենտերով՝ լողացող ստորակետի սխալներից խուսափելու համար։
const totalUSD = converted.reduce((cents, transaction) =>
  cents + Math.round(transaction.amount.value * 100), 0) / 100;

console.log("Normalized:", normalized);
console.log("Unique:", unique);
console.log("USD transactions:", converted);
console.log("Grouped:", grouped);
console.log("Total USD:", totalUSD.toFixed(2));
