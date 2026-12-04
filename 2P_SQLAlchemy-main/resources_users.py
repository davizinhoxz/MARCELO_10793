from sqlalchemy.orm import sessionmaker
from models import User, db

def register_user(u: User):
    Session = sessionmaker() # Variavel que permite criar uma conexao
    
    # Contect Maneger
    with Session(bind=db) as session:
        user_found = session.query(User).filter(User.username==u.username).first()
        # SELECT * from user WHERE username = u.username LIMIT 1
        if user_found:
            raise ValueError("Already exists an user with this username")
        else:
            try:
                session.add(u)
                session.commit()
                print("User created with sucess")
            except Exception as e:
                session.rollback()
                print(f"Erro: {e}")
                
                
nu = User("admin", "Administrator",True,True)
register_user(nu)
                        
