from ._anvil_designer import EntryFormTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server
import anvil.users
from datetime import datetime

class EntryForm(EntryFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)

    if not anvil.users.get_user():
      open_form('MainForm')
      return

    self.drop_down_skin.items = ['Clear', 'Mild', 'Moderate', 'Severe']
    self.drop_down_mood.items = ['Happy', 'Neutral', 'Stressed', 'Sad']
    self.date_picker_entry.date = datetime.now().date()
    self.load_existing_entry()

  def load_existing_entry(self):
    selected_date = self.date_picker_entry.date
    if not selected_date:
      return

    entry = anvil.server.call('get_entry_by_date', selected_date)

    if entry:
      self.drop_down_skin.selected_value = entry['skin_condition']
      self.drop_down_mood.selected_value = entry['mood']
      self.text_box_triggers.text = entry['triggers']
      self.text_area_notes.text = entry['notes']
      self.button_submit.text = 'Update Entry'
      self.label_status.text = 'Editing existing entry'
      self.label_status.foreground = '#4ECDC4'
    else:
      self.drop_down_skin.selected_value = None
      self.drop_down_mood.selected_value = None
      self.text_box_triggers.text = ''
      self.text_area_notes.text = ''
      self.button_submit.text = 'Save Entry'
      self.label_status.text = ''

  def date_picker_entry_change(self, **event_args):
    self.load_existing_entry()

  def button_submit_click(self, **event_args):
    if not self.date_picker_entry.date:
      alert("Please select a date")
      return

    if not self.drop_down_skin.selected_value:
      alert("Please select a skin condition")
      return

    if not self.drop_down_mood.selected_value:
      alert("Please select a mood")
      return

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
      self.timer_clear.interval = 1.5

    except Exception as e:
      alert(f"Error saving entry: {str(e)}")

  def timer_clear_tick(self, **event_args):
    self.timer_clear.interval = 0
    self.label_status.text = ''
    self.date_picker_entry.date = datetime.now().date()
    self.load_existing_entry()

  def button_back_click(self, **event_args):
    open_form('MainForm')

  def button_dashboard_click(self, **event_args):
    open_form('DashboardForm')