from guizero import App, Text

message = """Loops within loops again
A silent function returns
The logic is clear"""

app = App(title="Haiku", width=360, height=160)

# TODO: Show the message with a Text widget
message = Text(
    app,
    text="Loops within loops again "
         "A silent function returns"
         "The logic is clear",
size = 24,
font = "Italic",
color = "white",
bg = "navy")
# TODO: Style it with bg, color, font, and italic



app.display()
