# This line imports the UI template that Anvil generated for my main screen.
# Concept: import/module; using a generated class as a base layout.
from ._anvil_designer import MainFormTemplate

# This pulls in Anvil's core UI components (like Labels and Buttons) so I can use them.
# Concept: import/module; library of UI classes and functions.
from anvil import *

# This imports the server module so I can call server functions if needed later.
# Concept: import/module; prepares for client↔server communication.
import anvil.server

# This imports Anvil’s built-in user authentication tools (login, logout, get_user).
# Concept: import/module; will be used for authentication logic.
import anvil.users


# I define my main screen (form) as a Python class that extends the template.
# Concept: class/inheritance; creates a custom component with behavior.
class MainForm(MainFormTemplate):

  # This is the constructor that runs when the form is created.
  # Concept: function/method with parameters (**properties is a dictionary of settings).
  def __init__(self, **properties):
    # This initialises the UI components defined in the designer with the given properties.
    # Concept: function call; sets up the visual parts of the form.
    self.init_components(**properties)

    # I store the currently logged-in user (or None) in a variable on the form.
    # Concept: variable assignment; may hold a dictionary-like user object or None (Boolean-ish falsy).
    self.user = anvil.users.get_user()

    # After I know who the user is, I update which buttons/labels should show.
    # Concept: function call; separates display logic into its own method for clarity/reuse.
    self.update_ui()


  # This function updates the text and visibility of UI elements based on login state.
  # Concept: function/method; encapsulates UI logic so I can call it from multiple places.
  def update_ui(self):
    # If a user object exists, it means someone is logged in.
    # Concept: if/else (Boolean logic); truthiness check on self.user.
    if self.user:
      # Show a simple welcome message to return users.
      # Concept: strings; setting a component property (label text).
      self.label_welcome.text = "Welcome back!"

      # Hide the Login button because they’re already logged in.
      # Concept: Boolean property; controls component visibility.
      self.button_login.visible = False

      # Show the logout and navigation buttons now that access makes sense.
      # Concept: Boolean properties; basic UI state management.
      self.button_logout.visible = True
      self.button_dashboard.visible = True
      self.button_new_entry.visible = True
      self.button_history.visible = True

    else:
      # If no user, show a friendly landing message with the app’s purpose.
      # Concept: strings; communicating state to the user.
      self.label_welcome.text = "Welcome to Dear Acne - Your Skin & Mood Tracker"

      # Show Login (needed), hide everything else until they authenticate.
      # Concept: Boolean properties; simple access control in the UI.
      self.button_login.visible = True
      self.button_logout.visible = False
      self.button_dashboard.visible = False
      self.button_new_entry.visible = False
      self.button_history.visible = False


  # This function runs when the Login button is clicked in the UI.
  # Concept: event handling (button click) → function call; parameters carry event data.
  def button_login_click(self, **event_args):
    # Open Anvil’s built-in login form to authenticate the user.
    # Concept: function call; uses a prebuilt dialog to handle credentials.
    anvil.users.login_with_form()

    # After login, I refresh my local user variable so the UI can react.
    # Concept: variable assignment; state refresh after an event.
    self.user = anvil.users.get_user()

    # Re-run the UI logic to show/hide the right buttons now that state changed.
    # Concept: function call; keeps state management in one place.
    self.update_ui()


  # This function runs when the Logout button is clicked.
  # Concept: event handling; clears auth state and updates UI.
  def button_logout_click(self, **event_args):
    # Tell Anvil to log the current user out.
    # Concept: function call; changes authentication state.
    anvil.users.logout()

    # Reset my local user variable to None to represent “no one logged in”.
    # Concept: variable assignment; None as a special value used in logic checks.
    self.user = None

    # Call the same UI update so components reflect the logged-out state.
    # Concept: function call; reusing logic avoids duplication.
    self.update_ui()


  # When the Dashboard button is clicked, switch to the DashboardForm.
  # Concept: event handling + navigation; function call with a string parameter naming the form.
  def button_dashboard_click(self, **event_args):
    # I pass the form name as a string. This keeps navigation simple and readable.
    # Concept: strings as parameters; calls Anvil’s form navigation function.
    open_form('DashboardForm')


  # When the New Entry button is clicked, go to the EntryForm where the user can add data.
  # Concept: event handling + navigation; function call.
  def button_new_entry_click(self, **event_args):
    # Again, I navigate using the form’s name as a string.
    # Concept: strings/parameters; consistent pattern for screen changes.
    open_form('EntryForm')


  # When the History button is clicked, navigate to a form that shows past entries.
  # Concept: event handling + navigation; function call.
  def button_history_click(self, **event_args):
    # Same navigation approach: name of the target form as a string.
    # Concept: strings/parameters; keeps code consistent and easy to scan.
    open_form('HistoryForm')
