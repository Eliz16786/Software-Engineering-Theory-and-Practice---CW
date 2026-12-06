Copy the repository then run the setup.bat
It should setup the virtual environment for you,
Check and install the requirements
If there are any issues: open VSCode, 
    open the folder in the explorer,
    open a Terminal and run: 
        python -m venv venv,
        pip install fastapi uvicorn python-multipart,
        pip install pytest httpx


You can run it locally by entering this in the terminal:
    uvicorn main:app --reload

Go to: 
    http://127.0.0.1:8000/docs

And you should see Hello World, and the Document uploader.
You can test both by opening them up and clicking "Try it out"

There is a file in the "uploads" folder already, you can rename it and use it for testing, or use your own Docx or PDF

ctrl + c in the terminal to shut it down.