
num = 5
const factorial = (num) => {
    let fact = 1

    for (i = 1; i <= num; i++) {
        fact = i * fact
        console.log(fact)
    }
    return fact
}

console.log(factorial(5))

// Average

arr = [2, 3, 51, 3]
arr2 = [2, 3, 51, 33]

function getAvg(arr) {
    total = arr.reduce((acc, cur) => acc + cur, 0)

    return total / arr.length

}

console.log(getAvg(arr))

// check arrays are equal or not

function checkArr(arr , arr2){
    if(arr.length != arr2.length){
        return false;
    }

    return arr.every((curVal,index)=>curVal ==arr2[index])
}

console.log(checkArr(arr,arr2))