// Task 5: Convert the first argument to an integer
#!/usr/bin/node
const number = parseInt(process.argv[2], 10);

if (Number.isNaN(number)) {
  console.log('Not a number');
} else {
  console.log(`My number: ${number}`);
}
