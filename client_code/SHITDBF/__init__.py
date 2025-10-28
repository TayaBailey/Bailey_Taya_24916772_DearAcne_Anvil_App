from ._anvil_designer import SHITDBFTemplate
from anvil import *

class SHITDBF(SHITDBFTemplate):
  def __init__(self, **properties):
    # Set item to empty dict if not provided
    if 'item' not in properties:
      properties['item'] = {}

    self.init_components(**properties)

    # Initialize plots after init_components
    try:
      if hasattr(self, 'plot_skin'):
        self.plot_skin.data = []
    except:
      pass

    try:
      if hasattr(self, 'plot_mood'):
        self.plot_mood.data = []
    except:
      pass

  def button_new_entry_click(self, **event_args):
    open_form('EntryForm')

  def button_history_click(self, **event_args):
    open_form('HistoryForm')

  def button_home_click(self, **event_args):
    open_form('MainForm')
    