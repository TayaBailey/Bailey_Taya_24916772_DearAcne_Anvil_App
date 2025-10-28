from ._anvil_designer import MainFormTemplate
from anvil import *
import anvil.server
import anvil.users

class MainForm(MainFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)
    self.user = anvil.users.get_user()
    self.update_ui()

  def update_ui(self):
    if self.user:
      self.label_welcome.text = "Welcome back!"
      self.button_login.visible = False
      self.button_logout.visible = True
      self.button_dashboard.visible = True
      self.button_new_entry.visible = True
      self.button_history.visible = True
    else:
      self.label_welcome.text = "Welcome to Dear Acne - Your Skin & Mood Tracker"
      self.button_login.visible = True
      self.button_logout.visible = False
      self.button_dashboard.visible = False
      self.button_new_entry.visible = False
      self.button_history.visible = False

  def button_login_click(self, **event_args):
    anvil.users.login_with_form()
    self.user = anvil.users.get_user()
    self.update_ui()

  def button_logout_click(self, **event_args):
    anvil.users.logout()
    self.user = None
    self.update_ui()

  def button_dashboard_click(self, **event_args):
    """Called when the Dashboard button is clicked"""
    from DashboardForm import DashboardForm
    self.content_panel.clear()
    self.content_panel.add_component(DashboardForm())

  def button_new_entry_click(self, **event_args):
    from EntryForm import EntryForm
    self.content_panel.clear()
    self.content_panel.add_component(EntryForm())

  def button_history_click(self, **event_args):
    """Called when the History button is clicked"""
    from HistoryForm import HistoryForm
    self.content_panel.clear()
    self.content_panel.add_component(HistoryForm())

