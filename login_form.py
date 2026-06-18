import sys # sys is used to interact with the Python interpreter
from PyQt5.QtWidgets import (
  QApplication, # Creates the application object
  QWidget, # Creates the main window
  QLabel, # Used to display text labels
  QLineEdit, # Used for text input fields
  QPushButton, # Used to create buttons
  QVBoxLayout # Used to arrange widgets vertically
)
# LoginForm inherits properties and methods from QWidget
class LoginForm(QWidget):
  def __init__(self): # Automatically executes when an object of this class is created
    super().__init__() # Call the constructor of the parent class (QWidget)
    self.setWindowTitle("Login Form") # Set the title displayed on the window
    # Parameters: x-position, y-position, width, height
    self.setGeometry(200, 200, 300, 200)
    # Create a vertical layout object
    layout = QVBoxLayout() # Widgets added to this layout will appear one below another
    self.username_label = QLabel("Username")
    self.username_input = QLineEdit() # Create a text input field for entering username
    self.password_label = QLabel("Password")
    self.password_input = QLineEdit() # Create a text input field for entering password
    # Password will appear as dots or stars(characters hidden)
    self.password_input.setEchoMode(QLineEdit.Password)
    self.login_button = QPushButton("Login")
    layout.addWidget(self.username_label)
    layout.addWidget(self.username_input)
    layout.addWidget(self.password_label)
    layout.addWidget(self.password_input)
    layout.addWidget(self.login_button)
    # Apply the layout to the window
    self.setLayout(layout) # This tells the window how widgets should be arranged

if __name__ == "__main__":
  # Create an application object
  app = QApplication(sys.argv) # sys.argv passes command-line arguments to the application
  window = LoginForm() # Create an object of LoginForm class
  window.show() # Display the window on the screen
  # Start the event loop
  sys.exit(app.exec_()) # Keeps the application running until the window is closed