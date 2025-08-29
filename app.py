import os
from typing import Any, List

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="BFHL API", version="1.0.0")



class InputData(BaseModel):
    data: List[Any]



def make_user_info():
    full_name = os.getenv("FULL_NAME", "shreyas das")
    dob = os.getenv("DOB_DDMMYYYY", "19082004")  
    email = os.getenv("EMAIL", "shreyas4919@gmail.com")
    roll = os.getenv("ROLL_NUMBER", "22bce0882")

    full_name_key = "_".join(full_name.strip().lower().split())
    user_id = f"{full_name_key}_{dob}"
    return user_id, email, roll


def alternating_caps_reverse(s: str) -> str:
    rev = s[::-1]
    out = []
    for i, ch in enumerate(rev):
        out.append(ch.upper() if i % 2 == 0 else ch.lower())
    return "".join(out)



@app.get("/")
def root():
    return {"status": "ok", "message": "Use POST /bfhl"}


@app.post("/bfhl")
def bfhl(payload: InputData):
    items = payload.data

    odd_numbers: List[str] = []
    even_numbers: List[str] = []
    alphabets: List[str] = []
    specials: List[str] = []
    letters_for_concat: List[str] = []
    total = 0

    for item in items:
        s = str(item)

        if s.isdigit():  
            n = int(s)
            (even_numbers if n % 2 == 0 else odd_numbers).append(s)
            total += n
        elif s.isalpha(): 
            alphabets.append(s.upper())
            letters_for_concat.append(s)
        else: 
            specials.append(s)

    concat_string = alternating_caps_reverse("".join(letters_for_concat))
    user_id, email, roll = make_user_info()

    return {
        "is_success": True,
        "user_id": user_id,
        "email": email,
        "roll_number": roll,
        "odd_numbers": odd_numbers,
        "even_numbers": even_numbers,
        "alphabets": alphabets,
        "special_characters": specials,
        "sum": str(total),
        "concat_string": concat_string,
    }
