// Intended behavior: print numbers
// Range: from 1 to 5
function printNumbers() {
  const start = 1;
  const end = 5;

  for (let number = start; number < end; number++) {
    console.log(number);
  }

  console.log("Sequence finished");
}

printNumbers();
