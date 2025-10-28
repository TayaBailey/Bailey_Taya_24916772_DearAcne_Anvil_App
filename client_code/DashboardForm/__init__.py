from ._anvil_designer import DashboardFormTemplate
from anvil import *

class DashboardForm(DashboardFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)
    # Initialize the plot after init_components
    self.plot_skin.data = []

  def button_new_entry_click(self, **event_args):
    open_form('EntryForm')

  def button_history_click(self, **event_args):
    open_form('HistoryForm')

  def button_home_click(self, **event_args):
    open_form('MainForm')