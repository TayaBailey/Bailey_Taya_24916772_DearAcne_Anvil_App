from ._anvil_designer import EntryFormTemplate
from anvil import *

class EntryForm(EntryFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)
    # Example: set dropdown options if not set in Designer
    self.drop_down_skin.items = ['Clear', 'Mild', 'Moderate', 'Severe']
    self.drop_down_mood.items = ['Happy', 'Neutral', 'Stressed', 'Sad']

  # ===== Button Actions =====
  def button_submit_click(self, **event_args):
    """Simulate submitting entry"""
    alert("Entry saved (demo).")
    main_form = get_open_form()
    main_form.content_panel.clear()
    main_form.content_panel.add_component(DashboardForm())

  def button_cancel_click(self, **event_args):
    """Cancel entry and return to Dashboard"""
    main_form = get_open_form()
    main_form.content_panel.clear()
    main_form.content_panel.add_component(DashboardForm())

  def button_history_click(self, **event_args):
    """View History"""
    main_form = get_open_form()
    main_form.content_panel.clear()
    main_form.content_panel.add_component(HistoryForm())

  def button_dashboard_click(self, **event_args):
    """Return to Dashboard"""
    main_form = get_open_form()
    main_form.content_panel.clear()
    main_form.content_panel.add_component(DashboardForm())

  def button_back_click(self, **event_args):
    """This method is called when the button is clicked"""
    main_form = get_open_form()
    main_form.content_panel.clear()

# Import after class
from DashboardForm import DashboardForm
from HistoryForm import HistoryForm