# ---- Client Code (EntryForm) ----
from ._anvil_designer import EntryFormTemplate
from anvil import *
import anvil.server
import anvil.users
from datetime import datetime

class EntryForm(EntryFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)

    # Check authentication
    if not anvil.users.get_user():
      open_form('MainForm')
      return

      # Set up dropdowns
    self.drop_down_skin.items = ['Clear', 'Mild', 'Moderate', 'Severe']
    self.drop_down_mood.items = ['Happy', 'Neutral', 'Stressed', 'Sad']

    # Set default date to today
    self.date_picker_entry.date = datetime.now().date()

    # Load existing entry if available
    self.load_existing_entry()

  def load_existing_entry(self):
    """Load existing entry for selected date if it exists"""
    selected_date = self.date_picker_entry.date
    if not selected_date:
      return

    entry = anvil.server.call('get_entry_by_date', selected_date)

    if entry:
      # Populate form with existing data
      self.drop_down_skin.selected_value = entry['skin_condition']
      self.drop_down_mood.selected_value = entry['mood']
      self.text_box_triggers.text = entry['triggers']
      self.text_area_notes.text = entry['notes']
      self.button_submit.text = 'Update Entry'
      self.label_status.text = 'Editing existing entry'
      self.label_status.foreground = '#4ECDC4'
    else:
      # Clear form for new entry
      self.drop_down_skin.selected_value = None
      self.drop_down_mood.selected_value = None
      self.text_box_triggers.text = ''
      self.text_area_notes.text = ''
      self.button_submit.text = 'Save Entry'
      self.label_status.text = ''

  def date_picker_entry_change(self, **event_args):
    """When date changes, load that date's entry if it exists"""
    self.load_existing_entry()

  def button_submit_click(self, **event_args):
    """Save or update the entry"""
    # Validate inputs
    if not self.date_picker_entry.date:
      alert("Please select a date")
      return

    if not self.drop_down_skin.selected_value:
      alert("Please select a skin condition")
      return

    if not self.drop_down_mood.selected_value:
      alert("Please select a mood")
      return

      # Save entry
    try:
      anvil.server.call(
        'add_skin_entry',
        self.date_picker_entry.date,
        self.drop_down_skin.selected_value,
        self.drop_down_mood.selected_value,
        self.text_box_triggers.text,
        self.text_area_notes.text
      )

      self.label_status.text = '✓ Entry saved successfully!'
      self.label_status.foreground = '#6BCF7F'

      # Clear form after 1.5 seconds and reset to today
      self.timer_clear.interval = 1.5

    except Exception as e:
      alert(f"Error saving entry: {str(e)}")

  def timer_clear_tick(self, **event_args):
    """Clear the success message and reset form"""
    self.timer_clear.interval = 0
    self.label_status.text = ''

    # Reset to today's date
    self.date_picker_entry.date = datetime.now().date()
    self.load_existing_entry()

  def button_back_click(self, **event_args):
    """Return to main form"""
    open_form('MainForm')

  def button_dashboard_click(self, **event_args):
    """Navigate to dashboard"""
    open_form('DashboardForm')

