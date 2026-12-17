export abstract class Conta{
    private nome: string
    private  readonly numeroConta: number
    saldo: number = 0
    private status: boolean = true
    constructor(nome: string, numeroConta: number){
        this.nome = nome
        this.numeroConta = numeroConta
    }

    setNome = (nome: string): void => {
        this.nome = nome
        console.log("Nome alterado com sucesso!")
    }
    getNome = (): string => {
        return this.nome
    }
    
    depositar = (): void => {
        if(this.validarStatus()){
            console.log("deposito realizado.")
        }
    }
    sacar = (): void => {
        console.log("saque realizado.")
    }
    getSaldo = (): void => {
        console.log(this.saldo)
    }

    private validarStatus = (): boolean => {
        if(this.status){
            return this.status
        }

        throw new Error()
    }

}