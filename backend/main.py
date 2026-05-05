from fastapi import FastAPI, HTTPException, status
from database import init_db
import crud
from schemas import MemberCreate, MemberUpdate, MemberPatch


app = FastAPI(title="Sport Club API")
@app.on_event("startup")
def startup():
    init_db()


@app.get("/members")
def get_members():
    return crud.get_all_members()

@app.get("/members/{member_id}")
def get_member(member_id: int):
    member = crud.get_member_by_id(member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Клиент не найден")
    return member

@app.post("/members", status_code=status.HTTP_201_CREATED)
def create_member(member: MemberCreate):
    new_id = crud.create_member(member.model_dump())
    return {"id": new_id, "message": "Клиент добавлен"}

@app.put("/members/{member_id}")
def update_member(member_id: int, member: MemberUpdate):
    existing = crud.get_member_by_id(member_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Клиент не найден")
    crud.update_member(member_id, member.model_dump())
    return {"message": "Данные обновлены"}

@app.delete("/members/{member_id}")
def delete_member(member_id: int):
    existing = crud.get_member_by_id(member_id)
    if not existing:
        raise HTTPException(status_code=404, detail="Клиент не найден")
    crud.delete_member(member_id)
    return {"message": "Клиент удалён"}