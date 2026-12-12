
sent = "India is my country"

function generateHash(sent) {
    if (sent.length > 280 || sent.trim().length === 0) {
        return false
    }

    words = sent.split(" ").map((curr) => curr.charAt(0).toUpperCase() + curr.slice(1))
    words = `#${words.join("")}`
    console.log(words)
    return words

}
console.log(generateHash(sent))