from ._anvil_designer import DashboardFormTemplate
from anvil import *
import anvil.server

class DashboardForm(DashboardFormTemplate):
  def __init__(self, **properties):
    self.init_components(**properties)
    # Initialize plots
    self.plot_skin.data = []
    self.plot_mood.data = []
    # Load data
    self.load_dashboard_data()
    self.load_stats()

  def load_dashboard_data(self):
    """Load and display trend data in plots"""
    try:
      data = anvil.server.call('get_dashboard_data', days=30)  # Last 30 days

      if data and data['dates']:
        # Skin condition plot - Sage Green
        self.plot_skin.data = [{
          'x': data['dates'],
          'y': data['skin_scores'],
          'type': 'scatter',
          'mode': 'lines+markers',
          'name': 'Skin Condition',
          'line': {'color': '#8FBC8F', 'width': 3},
          'marker': {'size': 10, 'color': '#6B8E6B'}
        }]

        self.plot_skin.layout = {
          'title': {
            'text': 'Skin Condition Trend (Last 30 Days)',
            'font': {'size': 18, 'color': '#5A7D5A'}
          },
          'xaxis': {
            'title': 'Date',
            'gridcolor': '#E8F5E9'
          },
          'yaxis': {
            'title': 'Condition Score',
            'ticktext': ['Severe', 'Moderate', 'Mild', 'Clear'],
            'tickvals': [1, 2, 3, 4],
            'gridcolor': '#E8F5E9'
          },
          'plot_bgcolor': '#F9FFF9',
          'paper_bgcolor': '#FFFFFF'
        }

        # Mood plot - Soft Blue/Lavender
        self.plot_mood.data = [{
          'x': data['dates'],
          'y': data['mood_scores'],
          'type': 'scatter',
          'mode': 'lines+markers',
          'name': 'Mood',
          'line': {'color': '#B19CD9', 'width': 3},
          'marker': {'size': 10, 'color': '#9370DB'}
        }]

        self.plot_mood.layout = {
          'title': {
            'text': 'Mood Trend (Last 30 Days)',
            'font': {'size': 18, 'color': '#7B68A8'}
          },
          'xaxis': {
            'title': 'Date',
            'gridcolor': '#F3E5F5'
          },
          'yaxis': {
            'title': 'Mood Score',
            'ticktext': ['Sad', 'Stressed', 'Neutral', 'Happy'],
            'tickvals': [1, 2, 3, 4],
            'gridcolor': '#F3E5F5'
          },
          'plot_bgcolor': '#FAF7FF',
          'paper_bgcolor': '#FFFFFF'
        }
      else:
        # No data yet
        self.plot_skin.data = []
        self.plot_mood.data = []
        alert("No entries yet. Add your first entry to see trends!")

    except Exception as e:
      alert(f"Error loading dashboard data: {e}")

  def load_stats(self):
    """Load and display summary statistics"""
    try:
      stats = anvil.server.call('get_stats_summary')

      if stats:
        self.label_total_entries.text = f"Total Entries: {stats['total_entries']}"
        self.label_streak.text = f"Current Streak: {stats['current_streak']} days"
        self.label_common_skin.text = f"Most Common Skin: {stats['most_common_skin']}"
        self.label_common_mood.text = f"Most Common Mood: {stats['most_common_mood']}"

    except Exception as e:
      alert(f"Error loading stats: {e}")

  def button_new_entry_click(self, **event_args):
    open_form('EntryForm')

  def button_history_click(self, **event_args):
    open_form('HistoryForm')

  def button_home_click(self, **event_args):
    open_form('MainForm')

  def button_1_click(self, **event_args):
    """This method is called when the button is clicked"""
    pass

