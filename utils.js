/**
 * Formats a date string into a localized format.
 * @param {string} dateString 
 * @returns {string}
 */
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString();
}

/**
 * Calculates the sum of an array of numbers.
 * @param {number[]} numbers 
 * @returns {number}
 */
function calculateSum(numbers) {
    return numbers.reduce((acc, curr) => acc + curr, 0);
}

/**
 * Generates a random ID.
 * @returns {string}
 */
function generateId() {
    return Math.random().toString(36).substr(2, 9);
}

module.exports = {
    formatDate,
    calculateSum,
    generateId
};
