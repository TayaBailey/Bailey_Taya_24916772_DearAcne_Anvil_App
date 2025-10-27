import anvil.server
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
# This is a package.
# You can define variables and functions here, and use them from any form. For example, in a top-level form:
#
#    from ..MainForm import Package1
#from ._anvil_designer import DashboardFormTemplate
from anvil import *
import anvil.google.auth, anvil.google.drive
from anvil.google.drive import app_files
import plotly.graph_objects as go
import anvil.server
import anvil.users

class DashboardForm(DashboardFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)

    if not anvil.users.get_user():
      open_form('MainForm')
      return

    self.current_period = 30
    self.load_dashboard()

  def load_dashboard(self):
    self.label_loading.visible = True

    data = anvil.server.call('get_dashboard_data', self.current_period)
    stats = anvil.server.call('get_stats_summary')

    if data and stats:
      self.label_total_entries.text = f"Total Entries: {stats['total_entries']}"
      self.label_streak.text = f"Current Streak: {stats['current_streak']} days"
      self.label_common_skin.text = f"Most Common Skin: {stats['most_common_skin']}"
      self.label_common_mood.text = f"Most Common Mood: {stats['most_common_mood']}"

      if data['dates']:
        self.create_trend_chart(data)
        self.create_trigger_chart(data)
      else:
        self.plot_trends.data = []
        self.plot_triggers.data = []
        self.label_no_data.visible = True

    self.label_loading.visible = False

  def create_trend_chart(self, data):
    fig = go.Figure()

    fig.add_trace(go.Scatter(
      x=data['dates'],
      y=data['skin_scores'],
      mode='lines+markers',
      name='Skin Condition',
      line=dict(color='#FF6B6B', width=3),
      marker=dict(size=8)
    ))

    fig.add_trace(go.Scatter(
      x=data['dates'],
      y=data['mood_scores'],
      mode='lines+markers',
      name='Mood',
      line=dict(color='#4ECDC4', width=3),
      marker=dict(size=8)
    ))

    fig.update_layout(
      title='Skin & Mood Trends',
      xaxis_title='Date',
      yaxis_title='Score (1=Worst, 4=Best)',
      hovermode='x unified',
      template='plotly_white',
      height=400
    )

    self.plot_trends.data = fig

  def create_trigger_chart(self, data):
    if not data['trigger_count']:
      self.plot_triggers.data = []
      return

    triggers = list(data['trigger_count'].keys())
    counts = list(data['trigger_count'].values())

    fig = go.Figure(data=[
      go.Bar(
        x=triggers,
        y=counts,
        marker_color='#FFD93D',
        text=counts,
        textposition='auto'
      )
    ])

    fig.update_layout(
      title='Most Common Triggers',
      xaxis_title='Trigger',
      yaxis_title='Frequency',
      template='plotly_white',
      height=400
    )

    self.plot_triggers.data = fig

  def drop_down_period_change(self, **event_args):
    period_map = {
      '7 days': 7,
      '30 days': 30,
      '90 days': 90,
      'All time': 365
    }
    self.current_period = period_map.get(self.drop_down_period.selected_value, 30)
    self.load_dashboard()

  def button_back_click(self, **event_args):
    open_form('MainForm')

  def button_new_entry_click(self, **event_args):
    open_form('EntryForm')
#    Package1.say_hello()
#


def say_hello():
  print("Hello, world")
