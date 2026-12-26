class Car {
  constructor(brand, model, year, color) {
    this.brand = brand;
    this.model = model;
    this.year = year;
    this.color = color;
  }

  getInfo() {
    return `Սա ${this.brand} ${this.model} է, ${this.color} գույնի, արտադրված ${this.year} թվականին`;
  }

  getAge() {
    return 2026 - this.year;
  }
}

const cars = [
  new Car("Toyota", "Corolla", 2020, "սպիտակ"),
  new Car("BMW", "320i", 2018, "սև"),
];

cars.forEach((car) => {
  console.log(car.getInfo());
  console.log(`Տարիքը՝ ${car.getAge()} տարի`);
});
