from datetime import datetime, timedelta#timedelta isthe class inside the datetime module..we are using this to set an expiry time for jwt
#We use the python-jose library to:Create JWT,Decode JWT,Verify JWT
from jose import jwt,JWTError


SECRET_KEY = "attendance_secret_key"#When creating a token,the backend signs it using this secretkey digitally

ALGORITHM = "HS256"#This is the cryptographic algorithm used to sign the token

ACCESS_TOKEN_EXPIRE_MINUTES = 60 #The token remains valid for 60 minutes...so After that,the user must log in again


def create_access_token(
    data: dict
):

    to_encode = data.copy()#to encode contain the copy of the data that is to be encoded into jwt
    #to expire after 60 minutes
    expire = datetime.utcnow() + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )
    #Add new key-value pairs exp:expires into data
    to_encode.update(
        {
            "exp": expire
        }
    )

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

#for decoding the token(data in jwt)againn into dict form after encoding,must have have to decode
def decode_access_token(
    token: str
):

    try:
#try is for just like this..try this block of code if everythings works good without error
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload #inside jwt, we store contents in dictionary..that dictionary is called payload...

    except JWTError:  #this is for raising an error when someone sends any otherthings other than jwt(token,ie,the text like eyJhb.....)

        return None
    