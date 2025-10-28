from ._anvil_designer import DashboardFormTemplate
from anvil import *

class DashboardForm(DashboardFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)
    # Initialize both Plot components AFTER init_components
    self.plot_skin.data = []  # Skin plot
    self.plot_mood.data = []  # Mood plot

  # ===== Navigation Buttons =====
  def button_new_entry_click(self, **event_args):
    """Go to Entry form"""
    main_form = get_open_form()
    main_form.content_panel.clear()
    main_form.content_panel.add_component(EntryForm())

  def button_history_click(self, **event_args):
    """Go to History form"""
    main_form = get_open_form()
    main_form.content_panel.clear()
    main_form.content_panel.add_component(HistoryForm())

  def button_home_click(self, **event_args):
    """Return to MainForm - just clear content"""
    main_form = get_open_form()
    main_form.content_panel.clear()

  def plot_skin_click(self, points, **event_args):
    """This method is called when a data point on skin plot is clicked."""
    pass

  def plot_mood_click(self, points, **event_args):
    """This method is called when a data point on mood plot is clicked."""
    pass

# Import after class
from EntryForm import EntryForm
from HistoryForm import HistoryForm