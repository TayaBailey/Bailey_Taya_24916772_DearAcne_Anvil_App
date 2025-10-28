# Import the automatically generated design template for this form.
# Concept: import/module; connects this Python code to the EntryForm’s visual layout.
from ._anvil_designer import EntryFormTemplate

# Import all the Anvil UI tools (labels, buttons, dropdowns, alerts, etc.)
# Concept: import/module; gives access to Anvil’s components and built-in functions.
from anvil import *


# Define the EntryForm class, which controls the “Add New Entry” screen.
# Concept: class/inheritance; extends the base visual template with behaviour and logic.
class EntryForm(EntryFormTemplate):

  # The constructor runs when the EntryForm is opened.
  # Concept: function/method; initialises UI components and prepares data for the form.
  def __init__(self, **properties):
    # Initialise all visual components set up in the Anvil designer.
    # Concept: function call; sets up the layout defined visually.
    self.init_components(**properties)

    # I use 'hasattr' to make sure the dropdown components actually exist
    # before trying to assign items to them. This prevents errors if the
    # component names ever change or aren’t found.
    # Concept: conditional logic + safety check.

    # If the skin dropdown exists, fill it with a list of options.
    if hasattr(self, 'drop_down_skin'):
      # Assign a list of string values representing skin condition options.
      # Concept: list + strings; each element is a selectable string value.
      self.drop_down_skin.items = ['Clear', 'Mild', 'Moderate', 'Severe']

    # If the mood dropdown exists, fill it with a list of moods.
    if hasattr(self, 'drop_down_mood'):
      # Assign a list of string values representing mood options.
      # Concept: list + strings; populates another dropdown component.
      self.drop_down_mood.items = ['Happy', 'Neutral', 'Stressed', 'Sad']


  # This function runs when the Submit button is clicked.
  # Concept: event handling; responds to a user action.
  def button_submit_click(self, **event_args):
    # For now, this just shows a pop-up message confirming the save.
    # Concept: function call; uses an alert (a built-in UI feedback tool).
    alert("Entry saved (demo).")

    # After submission, I navigate back to the Dashboard to see the update.
    # Concept: function call with string parameter; changes which form is shown.
    open_form('DashboardForm')


  # This function runs when the Cancel button is clicked.
  # Concept: event handling; gives users a way to exit without saving.
  def button_cancel_click(self, **event_args):
    # Navigate back to the DashboardForm.
    # Concept: function call; basic navigation logic.
    open_form('DashboardForm')


  # This function runs when the History button is clicked.
  # Concept: event handling + navigation; allows quick access to past entries.
  def button_history_click(self, **event_args):
    # Switch to the HistoryForm to view previously logged data.
    # Concept: function call with string argument; consistent form navigation.
    open_form('HistoryForm')


  # This function runs when the Dashboard button is clicked.
  # Concept: event handling; another navigation shortcut for convenience.
  def button_dashboard_click(self, **event_args):
    # Go back to the DashboardForm to view trends or stats.
    open_form('DashboardForm')


  # This function runs when the Back button is clicked.
  # Concept: event handling; helps users return to the main menu.
  def button_back_click(self, **event_args):
    # Navigate back to the MainForm (the home screen of the app).
    open_form('MainForm')
