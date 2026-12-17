const arrayNUM: Array<number> = [1, 2, 3, 4, 5, 42]

const arraySTR: string[] = ['a', 'b', 'c', 'OLÁ MUNDO!']

console.log(arrayNUM[0])
console.log(arraySTR.length) // Tamanho do array

arrayNUM.push(9) // adiciona elementos
arrayNUM.pop() // remove elementos
console.log(arrayNUM)

// buscar valores através de uma condição
console.log(arrayNUM.find(num => num > 2))
console.log(arraySTR.find(str => str === "b"))
console.log("---------------------")

arrayNUM.forEach(num => {
    if(num % 2 === 0) {console.log(num)}
})

arraySTR.map(str => console.log(str))