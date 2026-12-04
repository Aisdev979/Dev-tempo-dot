const fs = require('fs');
const path = require('path');
const readline = require('readline');

const DATA_FILE = path.join(__dirname, 'expenses.json');

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

const ask = (question) =>
    new Promise((resolve) => rl.question(question, resolve));

const money = new Intl.NumberFormat('en-NG', {
    style: 'currency',
    currency: 'NGN'
});

// Load saved expenses
function loadExpenses() {
    if (!fs.existsSync(DATA_FILE)) return [];

    try {
        const data = JSON.parse(
            fs.readFileSync(DATA_FILE, 'utf8')
        );

        const valid = Array.isArray(data) && data.every((item) =>
            item &&
            typeof item.category === 'string' &&
            typeof item.description === 'string' &&
            Number.isFinite(item.amount) &&
            item.amount > 0 &&
            typeof item.date === 'string'
        );

        if (!valid) {
            throw new Error('Invalid expense data format.');
        }

        return data;

    } catch (error) {
        console.error(`Could not load expenses: ${error.message}`);
        process.exit(1);
    }
}

// Save expenses to JSON
function saveExpenses(expenses) {
    fs.writeFileSync(
        DATA_FILE,
        JSON.stringify(expenses, null, 2),
        'utf8'
    );
}

// Collect required information
async function askRequired(label) {
    while (true) {
        const value = (await ask(label)).trim();

        if (value) return value;

        console.log('This field cannot be empty.\n');
    }
}

// Add a new expense
async function addExpense(expenses) {
    console.log('\n--- Add Expense ---');

    let amount;

    while (true) {
        const input = (await ask('Amount (NGN): ')).trim();

        const valid = /^(?:\d+(?:\.\d{1,2})?|\.\d{1,2})$/.test(input);
        const value = Number(input);

        if (
            valid &&
            Number.isFinite(value) &&
            value > 0 &&
            Number.isSafeInteger(Math.round(value * 100))
        ) {
            amount = Math.round(value * 100) / 100;
            break;
        }

        console.log(
            'Enter a valid amount greater than zero (up to 2 decimal places).\n'
        );
    }

    const category = await askRequired('Category: ');
    const description = await askRequired('Description: ');

    const expense = {
        amount,
        category,
        description,
        date: new Date().toLocaleDateString('en-CA', {
            timeZone: 'Africa/Lagos'
        })
    };

    expenses.push(expense);

    try {
        saveExpenses(expenses);
        console.log('\nExpense saved successfully!\n');

    } catch (error) {
        expenses.pop();
        console.log(`Could not save expense: ${error.message}\n`);
    }
}

// Display expense records
function displayExpenses(expenses) {
    if (expenses.length === 0) {
        console.log('\nNo expenses found.\n');
        return;
    }

    console.log('\n--- Expense Records ---');

    expenses.forEach((expense, index) => {
        console.log(
            `${index + 1}. ${expense.date} | ${expense.category} | ${expense.description} | ${money.format(expense.amount)}`
        );
    });

    console.log('');
}

// Calculate total expenses
function showTotal(expenses) {
    const total = expenses.reduce(
        (sum, expense) => sum + Math.round(expense.amount * 100),
        0
    ) / 100;

    console.log(`\nTotal expenses: ${money.format(total)}\n`);
}

// Filter expenses by category
async function filterByCategory(expenses) {
    const category = await askRequired(
        '\nEnter category to search: '
    );

    const matches = expenses.filter((expense) =>
        expense.category.toLowerCase() === category.toLowerCase()
    );

    displayExpenses(matches);
}

// Main application
async function main() {
    const expenses = loadExpenses();

    console.log('\n================================');
    console.log('       CJ EXPENSE TRACKER');
    console.log('================================');

    while (true) {
        console.log('1. Add expense');
        console.log('2. View all expenses');
        console.log('3. View total expenses');
        console.log('4. Filter by category');
        console.log('5. Exit');

        const choice = (
            await ask('\nChoose an option (1-5): ')
        ).trim();

        switch (choice) {
            case '1':
                await addExpense(expenses);
                break;

            case '2':
                displayExpenses(expenses);
                break;

            case '3':
                showTotal(expenses);
                break;

            case '4':
                await filterByCategory(expenses);
                break;

            case '5':
                console.log(
                    '\nThank you for using CJ Expense Tracker. Goodbye!\n'
                );
                rl.close();
                return;

            default:
                console.log(
                    '\nInvalid option. Choose a number from 1 to 5.\n'
                );
        }
    }
}

main().catch((error) => {
    console.error(`Unexpected error: ${error.message}`);
    rl.close();
    process.exitCode = 1;
});