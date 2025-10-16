from ._anvil_designer import Form1Template
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class Form1(Form1Template):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.

  def continue_button_click(self, **event_args):
    """This method is called when the button is clicked"""
    pass

  def view_dashboard_button_click(self, **event_args):
    """This method is called when the button is clicked"""
    pass

  def mood_dropdown_change(self, **event_args):
    """This method is called when an item is selected"""
    pass

