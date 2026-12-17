const num: number = 15
if(num > 15) {
    console.log(num, " é maior que 15")
} else if (num === 15){
    console.log(num, "é igual que 15")
} else if (num < 15){
    console.log(num, "é menor que 15")
} else{
    console.log("Inválido")
}

const typeUser = {
    admin: 'Seja bem vindo admin',
    student: 'Você é um estudante',
    viewer: 'Você só pode zoiar'
}

const usuario = 'student'

function validateUser(user: string){
    console.log(typeUser[user as keyof typeof typeUser])
}

validateUser(usuario)