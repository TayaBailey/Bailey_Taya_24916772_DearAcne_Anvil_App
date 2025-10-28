from ._anvil_designer import ShitHistoryTemplate
from anvil import *

class ShitHistory(ShitHistoryTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)

  def button_dashboard_click(self, **event_args):
    open_form('DashboardForm')

  def button_new_entry_click(self, **event_args):
    open_form('EntryForm')

  def button_home_click(self, **event_args):
    open_form('MainForm')