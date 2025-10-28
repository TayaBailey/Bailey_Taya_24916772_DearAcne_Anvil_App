# Import the auto-generated design template for this form.
# Concept: import/module; links this Python logic file to its visual layout.
from ._anvil_designer import HistoryFormTemplate
from anvil import *
import anvil.server
class HistoryForm(HistoryFormTemplate):
  def __init__(self, **properties):
    # Initialise all visual components set up in Anvil’s designer.
    # Concept: function call; prepares the UI for use.
    self.init_components(**properties)

    # Load the user’s entry history when the form opens.
    # Concept: function call; separates logic into a reusable function.
    self.load_entries()


  # This function loads and formats the user’s past entries for display.
  # Concept: function/method; uses lists, dictionaries, and loops to handle data.
  def load_entries(self):
    """Load user's entries from the database"""
    try:
      # Call a server function that returns the user’s entries from the last 90 days.
      # Concept: function call with parameter; communicates with server-side code.
      entries = anvil.server.call('get_user_entries', days=90)  # Last 90 days

      # Create an empty list to store formatted data for the table.
      # Concept: variable assignment + list; used to hold dictionaries for each entry.
      formatted_entries = []

      # Loop through each entry returned from the server.
      # Concept: for loop/iteration; repeats actions for every item in a list.
      for entry in entries:
        # For each entry (a dictionary), create a new dictionary with clean data.
        # Concept: dictionary; key-value pairs represent column names and values.
        formatted_entries.append({
          # Convert the entry date into a readable string, or show “N/A” if missing.
          # Concept: string formatting + conditional expression; improves readability.
          'date': entry['date'].strftime('%Y-%m-%d') if entry['date'] else 'N/A',

          # Add the skin condition and mood directly from the entry dictionary.
          # Concept: strings from data; dictionary access by key.
          'skin_condition': entry['skin_condition'],
          'mood': entry['mood'],

          # Add triggers and notes, or blank strings if they’re missing.
          # Concept: logical operator `or`; provides default values for empty data.
          'triggers': entry['triggers'] or '',
          'notes': entry['notes'] or ''
        })

      # Assign the formatted list of dictionaries to the DataGrid component.
      # Concept: data binding; links a Python list to a UI component.
      self.data_grid_entries.items = formatted_entries

    except Exception as e:
      # If anything goes wrong (like the server not responding), show an alert.
      # Concept: try/except; handles runtime errors to prevent the app from crashing.
      alert(f"Error loading entries: {e}")


  # This function runs when the Dashboard button is clicked.
  # Concept: event handling; user interaction triggers a navigation action.
  def button_dashboard_click(self, **event_args):
    # Open the DashboardForm to return to the stats and graphs.
    # Concept: function call with string argument; screen navigation.
    open_form('DashboardForm')


  # This function runs when the New Entry button is clicked.
  # Concept: event handling; connects button clicks to functionality.
  def button_new_entry_click(self, **event_args):
    # Open the EntryForm where the user can add new data.
    # Concept: function call; switches app screens.
    open_form('EntryForm')


  # This function runs when the Home button is clicked.
  # Concept: event handling; provides navigation to the main menu.
  def button_home_click(self, **event_args):
    # Open the MainForm — the first screen of the app.
    # Concept: function call; uses a string parameter to choose which form to display.
    open_form('MainForm')
