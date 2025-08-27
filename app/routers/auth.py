from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from ..schemas import UserCreate, UserOut, LoginIn, Token, TokenRefresh, OAuth2Token
from ..models import User
from ..auth import get_db, hash_password, verify_password, create_access_token, create_refresh_token

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserOut, status_code=201)
def register(payload: UserCreate, db: Session = Depends(get_db)):
    from sqlalchemy.exc import IntegrityError
    user = User(username=payload.username, email=payload.email, hashed_password=hash_password(payload.password))
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(400, "Username or email already exists")
    db.refresh(user)
    return user

@router.post("/login", response_model=Token)
def login_form(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form.username).first()
    if not user or not verify_password(form.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return {"access": create_access_token(user.id, user.username), "refresh": create_refresh_token(user.id, user.username)}

@router.post("/login_json", response_model=Token)
def login_json(payload: LoginIn, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == payload.username).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access": create_access_token(user.id, user.username), "refresh": create_refresh_token(user.id, user.username)}

@router.post("/token", response_model=OAuth2Token)
def token(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form.username).first()
    if not user or not verify_password(form.password, user.hashed_password):
        raise HTTPException(401, "Invalid credentials")
    return {"access_token": create_access_token(user.id, user.username), "token_type": "bearer"}

@router.post("/refresh", response_model=Token)
def refresh(payload: TokenRefresh, db: Session = Depends(get_db)):
    import jwt
    from ..auth import SECRET_KEY, ALGORITHM
    try:
        decoded = jwt.decode(payload.refresh, SECRET_KEY, algorithms=[ALGORITHM])
        if decoded.get("type") != "refresh":
            raise Exception()
        uid, uname = int(decoded["sub"]), decoded["username"]
    except Exception:
        raise HTTPException(401, "Invalid refresh token")
    if not db.query(User).filter(User.id == uid).first():
        raise HTTPException(401, "User no longer exists")
    return {"access": create_access_token(uid, uname), "refresh": create_refresh_token(uid, uname)}
