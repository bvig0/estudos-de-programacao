import { Conta } from './Conta'

export class PessoaJuridica extends Conta {
    constructor(nome: string, numeroConta: number){
        super(nome, numeroConta)
    }

    getLoan = (): void => {
        console.log('Você pegou um emprestimo')
    }

    depositar = (): void => {
        console.log(`A empresa ${this.nome} depositou.`)
    }
}