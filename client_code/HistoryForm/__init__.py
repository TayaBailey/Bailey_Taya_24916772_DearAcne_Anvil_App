from ._anvil_designer import HistoryFormTemplate
from anvil import *
import anvil.server

class HistoryForm(HistoryFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)
    self.load_entries()

  def load_entries(self):
    """Load user's entries from the database"""
    try:
      entries = anvil.server.call('get_user_entries', days=90)  # Last 90 days
      # Format the data for the DataGrid
      formatted_entries = []
      for entry in entries:
        formatted_entries.append({
          'date': entry['date'].strftime('%Y-%m-%d') if entry['date'] else 'N/A',
          'skin_condition': entry['skin_condition'],
          'mood': entry['mood'],
          'triggers': entry['triggers'] or '',
          'notes': entry['notes'] or ''
        })
      self.data_grid_entries.items = formatted_entries
    except Exception as e:
      alert(f"Error loading entries: {e}")

  def button_dashboard_click(self, **event_args):
    open_form('DashboardForm')

  def button_new_entry_click(self, **event_args):
    open_form('EntryForm')

  def button_home_click(self, **event_args):
    open_form('MainForm')