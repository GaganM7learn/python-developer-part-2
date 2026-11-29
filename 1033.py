from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
def home_page(name: str = "Guest", topic: str = "nature") -> str:
    """Render an interactive webpage with text inputs and a dynamic photo."""
    # Generate a photo URL based on whatever word the user typed
    image_url = f"https://picsum.photos/seed/{topic}/400/250"

    return f"""
    <html>
        <body style="font-family: Arial; text-align: center; padding: 40px;">
            <h1>Hello, {name}!</h1>
            <p>Current photo keyword: <b>{topic}</b></p>

            <img src="{image_url}" alt="Dynamic photo" style="border-radius: 10px;" />

            <form action="/" method="get" style="margin-top: 20px;">
                <input type="text" name="name" placeholder="Type your name" value="{name}" />
                <input type="text" name="topic" placeholder="Type any word (e.g. space)" value="{topic}" />
                <button type="submit">Update Page & Photo</button>
            </form>
        </body>
    </html>
    """