from ._anvil_designer import HistoryFormTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server
import anvil.users

class HistoryForm(HistoryFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)

    if not anvil.users.get_user():
      open_form('MainForm')
      return

    self.current_period = 30
    self.load_history()

  def load_history(self):
    self.label_loading.visible = True
    entries = anvil.server.call('get_user_entries', self.current_period)
    self.repeating_panel_entries.items = entries

    if not entries:
      self.label_no_entries.visible = True
    else:
      self.label_no_entries.visible = False

    self.label_loading.visible = False

  def drop_down_period_change(self, **event_args):
    period_map = {
      'Last 7 days': 7,
      'Last 30 days': 30,
      'Last 90 days': 90,
      'All entries': 365
    }
    self.current_period = period_map.get(self.drop_down_period.selected_value, 30)
    self.load_history()

  def button_back_click(self, **event_args):
    open_form('MainForm')

  def drop_down_1_change(self, **event_args):
    """This method is called when an item is selected"""
    pass
