from passlib.context import CryptContext #passlib library is used to hash passwords
#bcrypt is the algo that the passlib supports
pwd_context = CryptContext( #creating a password manager.
    schemes=["bcrypt"],
    deprecated="auto" #deprecated is for..Passlib can recognize old hashes and help migrate them when we switch to a newer algo
)


def hash_password(
    password: str
):
    return pwd_context.hash(
        password
    )

#to cmpre and verify
def verify_password(
    plain_password: str,
    hashed_password: str
):
    return pwd_context.verify(
        plain_password,
        hashed_password
    )