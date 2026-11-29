from fastapi import FastAPI , Depends,HTTPException
from sqlmodel import Session,select 

@app.patch("/books/{book_id}/checkout")

def checkout_book(book_id :int , session: Session = Depends(get_session) , ) -> dict[str , str]:
    bd_book = session.get( book , book_id )
    if not bd_book :
        raise HTTPException( status_code= 404 , detail = "book is not found"  )
    if book.is_borrowed:
        raise HTTPException( status_code = 400 , detail= "Book is alreday checked out")

