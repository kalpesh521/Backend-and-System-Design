
function CreateHello(a, b) {
    sum = a + b
    return sum
}
// Anonymous function
var ans = function CreateHello(a, b) {
    sum = a + b
    return sum
}

//Invoke function
var ans2 = function CreateHello(a, b) {
    sum = a + b
    return sum
}(2, 9)

console.log(CreateHello(2, 3))
console.log(ans(5, 3))
console.log(ans2)

// function within function

function fun() {
    function f(a, b) {
        let sum = a + b
        return sum 
    }
    return f
}
let final = fun()
console.log(final(2,1))


//Object within function  

/**
 * @param {string} val
 * @return {Object}
 */
var expect = function(val) {
    
        function toBe(val1){
            if(val1 === val){
                return true
            }else throw new Error("Not Equal")
        }
        function notToBe(val1){

            if(val1 !== val){
                return true
            }else throw new Error("Equal")
        }
    

    return {
toBe,notToBe
    }
};

/**
 * expect(5).toBe(5); // true
 * expect(5).notToBe(5); // throws "Equal"
 */