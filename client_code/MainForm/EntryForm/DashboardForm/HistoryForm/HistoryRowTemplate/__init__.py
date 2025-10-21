from ._anvil_designer import HistoryRowTemplateTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.server

class HistoryRowTemplate(HistoryRowTemplateTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)

    if self.item:
      self.label_date.text = self.item['date'].strftime('%B %d, %Y')
      self.label_skin.text = f"Skin: {self.item['skin_condition']}"
      self.label_mood.text = f"Mood: {self.item['mood']}"
      self.label_triggers.text = f"Triggers: {self.item['triggers'] or 'None'}"
      self.label_notes.text = self.item['notes'] or 'No notes'

      skin_colors = {
        'Clear': '#6BCF7F',
        'Mild': '#FFD93D',
        'Moderate': '#FFA07A',
        'Severe': '#FF6B6B'
      }

  def button_edit_click(self, **event_args):
    """This method is called when the button is clicked"""
    pass

  def button_delete_click(self, **event_args):
    """This method is called when the button is clicked"""
    pass
self.label_skin.foreground = skin_colors.get(self.item['skin_condition'], '#000000')

def button_delete_click(self, **event_args):
  if confirm("Are you sure you want to delete this entry?"):
    try:
      anvil.server.call('delete_entry', self.item.get_id())
      self.parent.parent.parent.load_history()
    except Exception as e:
      alert(f"Error deleting entry: {str(e)}")

def button_edit_click(self, **event_args):
  from ..EntryForm import EntryForm
  entry_form = EntryForm()
  entry_form.date_picker_entry.date = self.item['date']
  entry_form.load_existing_entry()
  open_form(entry_form)