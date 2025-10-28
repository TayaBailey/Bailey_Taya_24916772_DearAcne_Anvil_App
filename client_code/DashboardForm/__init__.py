from ._anvil_designer import DashboardFormTemplate
from anvil import *

class DashboardForm(DashboardFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)
    # Initialize both plots after init_components
    self.plot_skin.data = []
    self.plot_mood.data = []

  def button_new_entry_click(self, **event_args):
    open_form('EntryForm')

  def button_history_click(self, **event_args):
    open_form('HistoryForm')

  def button_home_click(self, **event_args):
    open_form('MainForm')

  def button_1_click(self, **event_args):
    """This method is called when the button is clicked"""
    pass
