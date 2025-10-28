from ._anvil_designer import HistoryFormTemplate
from anvil import *

class HistoryForm(HistoryFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)

  def button_dashboard_click(self, **event_args):
    open_form('DashboardForm')

  def button_new_entry_click(self, **event_args):
    open_form('EntryForm')

  def button_home_click(self, **event_args):
    open_form('MainForm')