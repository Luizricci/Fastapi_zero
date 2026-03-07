from http import HTTPStatus

from fastapi import FastAPI

from fastapi_zero.schemas import Message, UserDB, UserPublic, UserSchema

app = FastAPI()

database = []  # bd em cache, para estudo


@app.get('/', status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {'message': 'olá mundo py'}


@app.post('/users/', status_code=HTTPStatus.CREATED, response_model=UserPublic)  # O response_model=UserPublic faz com que o pydantic não retorne a senha do user (serve como medida de segurança)
def create_user(user: UserSchema):  # Quando passo uma req do tipo user ele converte o user para o OBJ UserSchema
    user_with_id = UserDB(
        **user.model_dump(),
        id=len(database) + 1,
        # Pode ser Feito dessa forma acima ou definindo na mão os campos como abaixo:
        # username=user.username,
        # email=user.email,
        # password=user.password,
    )
    database.append(user_with_id)

    return user_with_id
