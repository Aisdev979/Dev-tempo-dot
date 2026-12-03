const readline = require('readline');

const rl = readline.createInterface({
input: process.stdin,
output: process.stdout
});

function askQuestion(question) {
return new Promise((resolve) => {
rl.question(question, resolve);
});
}

async function main() {
console.log('\n================================');
console.log('       CJ USER LOGGER');
console.log('================================\n');

console.log('Please provide your details below.\n');

// Full Name Validation
let name;

while (true) {
    name = (await askQuestion('Full Name: ')).trim();

    if (/^[\p{L}\p{N}\s'-]+$/u.test(name) && /\p{L}/u.test(name)) {
        break;
    }

    console.log(
        'Please enter a valid name. Letters are required; numbers are allowed.\n'
    );
}

// Age Validation
let age;

while (true) {
    const ageInput = await askQuestion('Age: ');
    age = Number(ageInput);

    if (
        ageInput.trim() !== '' &&
        Number.isInteger(age) &&
        age >= 1 &&
        age <= 120
    ) {
        break;
    }

    console.log(
        'Please enter a valid age (whole numbers from 1 to 120).\n'
    );
}

// Location Validation
let location;

while (true) {
    location = (await askQuestion('Location: ')).trim();

    if (/\p{L}/u.test(location)) {
        break;
    }

    console.log(
        'Please enter a valid location. Letters are required; numbers are allowed.\n'
    );
}

// Profession Validation
let profession;

while (true) {
    profession = (await askQuestion('Profession: ')).trim();

    if (/\p{L}/u.test(profession)) {
        break;
    }

    console.log(
        'Please enter a valid profession. Letters are required; numbers are allowed.\n'
    );
}

// Display Generated Profile
console.log('\n================================');
console.log('       PROFILE GENERATED');
console.log('================================');

console.log(`

Name       : ${name}
Age        : ${age}
Location   : ${location}
Profession : ${profession}
`);

console.log('================================');
console.log('Profile successfully generated!');
console.log('Thank you for using CJ User Logger.');
console.log('================================\n');

rl.close();

}

main();