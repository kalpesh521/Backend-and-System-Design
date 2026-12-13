let str = "KalpeshPawara"
let char = "a"
function checkCount(str , char){
    word = str.toLowerCase();
    char = char.toLowerCase();

    totalcount =word.split("").reduce((acc ,cur) =>{
        if (cur === char){
            acc++;
        }
        return acc
    }, 0)
    return totalcount;
}

console.log(checkCount(str,char))