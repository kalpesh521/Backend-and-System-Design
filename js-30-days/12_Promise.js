
// Promise

const myPromise= new Promise((resolve , reject)=>{
  setTimeout(function(){
    console.log("First called")
    resolve()
  },3000)
})


myPromise.then(function(){
    console.log("final called")
})

// Promise with async/await
function Loadfile(){
    return new Promise ((resolve , reject)=>{
        let fileloader = true
        if(fileloader){
            resolve("File has been loaded")
        }else{
            reject("File is not loaded")
        }
    })
}

async function getFile(){
    const value = await Loadfile();
    console.log(value)
}
getFile()