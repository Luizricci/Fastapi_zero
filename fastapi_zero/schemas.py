from pydantic import (
    BaseModel,  # É o modelo que vai ser usado para conversas JSON
    # serve para documentar ou setar como os dados serão trafegados
    EmailStr,  # Válidação para estrutura de Email
)


class Message(BaseModel):
    message: str


class UserSchema(BaseModel):
    username: str
    email: EmailStr
    password: str


class UserPublic(BaseModel):  # Uso para a req não retornar a senha por uma questão de segurança
    username: str
    email: EmailStr
    id: int


class UserDB(UserSchema):  # Herdo o Schema do User já feito
    id: int
