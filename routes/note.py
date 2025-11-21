from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from config.db import conn

note = APIRouter()
templates = Jinja2Templates(directory="templates")


@note.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    docs = conn.notes.notes.find({})
    newDocs = []

    for doc in docs:
        newDocs.append({
            "id": str(doc["_id"]),                # FIXED
            "title": doc.get("title", ""),        # FIXED
            "desc": doc.get("desc", ""),          # FIXED
            "important": doc.get("important", False),
        })

    return templates.TemplateResponse(
        "index.html",
        {"request": request, "newDocs": newDocs}
    )


@note.post("/")
async def create_item(request: Request):
    form = await request.form()
    formDict = dict(form)

    # FIXED: correct usage of get()
    formDict["important"] = True if formDict.get("important") == "on" else False

    conn.notes.notes.insert_one(formDict)

    return {"success": True}
