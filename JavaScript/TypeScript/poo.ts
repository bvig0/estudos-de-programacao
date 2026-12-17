// abstract class Conta{
//     nome: string
//     numeroConta: number
//     saldo: number = 0
//     constructor(nome: string, numeroConta: number){
//         this.nome = nome
//         this.numeroConta = numeroConta
//     }
    
//     depositar = () => {
//         console.log(this.nome, ", deposito realizado.")
//     }
//     sacar = () => {
//         console.log(this.nome, ", saque realizado.")
//     }
//     getSaldo = () => {
//         console.log(this.saldo)
//     }

// }
// class PessoaFisica extends Conta {
//     doc_id: number
//     constructor(doc_id: number, nome: string, numeroConta: number){
//         super(nome, numeroConta)
//         this.doc_id = doc_id
//     }
// }

// class PessoaJuridica extends Conta {
//     constructor(nome: string, numeroConta: number){
//         super(nome, numeroConta)
//     }

//     getLoan = () => {
//         console.log('Você pegou um emprestimo')
//     }
// }
import { PessoaFisica } from "./class/PessoaFisica"
import { PessoaJuridica } from "./class/PessoaJuridica"

const contaP1: PessoaFisica = new PessoaFisica(50, "Pitoco", 100)
console.log(contaP1)

const contaF1 : PessoaJuridica = new PessoaJuridica("SOX", 32)
console.log(contaF1)

