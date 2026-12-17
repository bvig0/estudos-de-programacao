let texto: string = 'Pitoco'
let numero: number = 2
let boleano: boolean = true

let cpf: string | number = 12345678900 // tipo caracter OU numerico
let seila: any = 35 // aceita qualquer tipo


// objetos e interfaces
interface Pessoa {
    nome: string,
    idade: number,
    profissao?: string // ? = torna ele opicional
}

const pessoa: Pessoa = {
    nome: 'Pitoco',
    idade: 0.11
}

const outraPessoa: Pessoa = {
    nome: 'Sox',
    idade: 3,
    profissao: 'comedor de sache'
}

// Array tipado
const arrayPessoa: Pessoa[] = [
    pessoa,
    outraPessoa
]
// OU
const arrayPessoa2: Array<Pessoa> = [
    pessoa,
    outraPessoa
]

const arrayNum: number[] = [
    1, 2, 3 
]

const arraySTR: Array<string> = [
    'a', 'b', 'c', 'OLÁ MUNDO!' 
]
