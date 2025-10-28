from ._anvil_designer import HistoryFormTemplate
from anvil import *

class HistoryForm(HistoryFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)
    # Initialize any components here

  def button_dashboard_click(self, **event_args):
    """Return to Dashboard"""
    main_form = get_open_form()
    main_form.content_panel.clear()
    main_form.content_panel.add_component(DashboardForm())

  def button_new_entry_click(self, **event_args):
    """Go to new entry"""
    main_form = get_open_form()
    main_form.content_panel.clear()
    main_form.content_panel.add_component(EntryForm())

  def button_home_click(self, **event_args):
    """Return to home - clear content"""
    main_form = get_open_form()
    main_form.content_panel.clear()

# Import after class
from DashboardForm import DashboardForm
from EntryForm import EntryForm