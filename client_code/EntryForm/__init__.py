from ._anvil_designer import EntryFormTemplate
from anvil import *

class EntryForm(EntryFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)
    # populate dropdowns for skin condition and mood 
    if hasattr(self, 'drop_down_skin'):
      self.drop_down_skin.items = ['Clear', 'Mild', 'Moderate', 'Severe']
    if hasattr(self, 'drop_down_mood'):
      self.drop_down_mood.items = ['Happy', 'Neutral', 'Stressed', 'Sad']

  def button_submit_click(self, **event_args):
    alert("Entry saved (demo).")
    open_form('DashboardForm')

  def button_cancel_click(self, **event_args):
    open_form('DashboardForm')

  def button_history_click(self, **event_args):
    open_form('HistoryForm')

  def button_dashboard_click(self, **event_args):
    open_form('DashboardForm')

  def button_back_click(self, **event_args):
    open_form('MainForm')