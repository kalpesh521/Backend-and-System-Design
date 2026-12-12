const sentence = "India is my country";

const longestWord = (sentence) => {
    const trimmed = sentence.trim();
    if (trimmed === "") {
        return null;
    }

    const words = trimmed.split(/\s+/);

    // Method 1
    // return [...words].sort((a, b) => b.length - a.length)[0];

    // Method 2
    return words.reduce((accum, cur) => (cur.length > accum.length ? cur : accum), "");
};

console.log(longestWord(sentence)); // country
