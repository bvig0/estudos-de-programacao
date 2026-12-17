# pip install sqlalchemy pymysql
from sqlalchemy import create_engine, Integer, String, select
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session

senha = input("Digite a sua senha: ")
engine = create_engine(
    f"mysql+pymysql://root:{senha}@localhost/aprendendo_mysql"
)

# Conexão - estabelece a comunicação entre o Python e o servidor MySQL.
session = Session(engine)

class Base(DeclarativeBase):
    pass
class Cliente(Base):
    __tablename__ = "clientes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(100), nullable=False)
    idade: Mapped[int] = mapped_column(Integer, nullable=False)

# Criando clientes
# cliente1 = Cliente(nome="Teste", idade=21)
# session.add(cliente1)
# session.commit() # Confirma as alterações realizadas no banco de dados.

# Mostrando todos clientes
clientes = session.scalars(select(Cliente)).all()
for cliente in clientes:
    print(cliente.id, cliente.nome, cliente.idade)

print("--------------------")

# Mostrando apenas um clientes
id_escolhido = int(input("Digite o id do cliente que deseja ver: "))
cliente_id = session.get(Cliente, id_escolhido)
print(cliente_id.nome)
print("--------------------")

cliente_condicao = session.scalars(
    select(Cliente).where(Cliente.nome == "João Silva")
).first()
print(cliente_condicao.id, cliente_condicao.nome)
print("--------------------")

# Atualizando um dado do cliente
cliente_atualizar = session.get(Cliente, 24)
cliente_atualizar.nome = "Pitoco Afonso"
session.commit()
print(cliente_atualizar.nome)

# Deletando um cliente
id_escolhido = int(input("Digite o id do cliente que deseja deletar: "))
cliente_deletar = session.get(Cliente, id_escolhido)
session.delete(cliente_deletar)
session.commit()


session.close() # encerra a sessão e libera os recursos utilizados.
engine.dispose() # descarta o pool de conexões do engine.
