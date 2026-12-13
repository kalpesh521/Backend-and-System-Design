
const isPallindrome = (str) => {
    str = str.toLowerCase().replace(/\W/g, "")
    let r_str = str.split("").reverse().join("")
    console.log(r_str);
    return str == r_str ? true : false;
}

console.log(isPallindrome("madam"))
console.log(isPallindrome("madamq"))

let arr = [3,5,1,7,2]

console.log(Math.max(...arr))

// spread operator convert arr to numbers