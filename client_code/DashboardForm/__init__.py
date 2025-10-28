# Import the automatically generated design template for this form.
# Concept: import/module; connects this Python file to its visual layout.
from ._anvil_designer import DashboardFormTemplate

# Import all the main Anvil UI tools (labels, plots, buttons, etc.)
# Concept: import/module; gives access to Anvil’s user interface components.
from anvil import *

# Import server connection tools so I can call server-side functions.
# Concept: import/module; enables communication between client and server.
import anvil.server


# This class defines my Dashboard screen, which shows charts and summary data.
# Concept: class/inheritance; this form extends the base template with behaviour.
class DashboardForm(DashboardFormTemplate):

  # The constructor runs when the DashboardForm opens.
  # Concept: function/method; initialises variables and sets up the UI.
  def __init__(self, **properties):
    # Initialise the UI components defined in Anvil’s visual designer.
    # Concept: function call; sets up all components on screen.
    self.init_components(**properties)

    # Set both plot components to start empty so they can be filled with data later.
    # Concept: variable assignment + lists; these will hold chart data dictionaries.
    self.plot_skin.data = []
    self.plot_mood.data = []

    # Call custom functions that handle loading of real dashboard data and summary stats.
    # Concept: function call; breaks tasks into smaller reusable functions.
    self.load_dashboard_data()
    self.load_stats()


  # This function loads the skin and mood trend data and displays it on plots.
  # Concept: function/method; includes server calls, lists, and dictionaries.
  def load_dashboard_data(self):
    """Load and display trend data in plots"""
    try:
      # Ask the server for the last 30 days of data.
      # Concept: function call + parameter; client-server communication passing an integer argument.
      data = anvil.server.call('get_dashboard_data', days=30)  # Last 30 days

      # If the server sent data (a dictionary containing lists of values)…
      # Concept: if/else control flow; truthy check on data structures.
      if data and data['dates']:
        # Build the first chart for skin condition.
        # Concept: list of dictionaries; each dictionary defines one line on the chart.
        self.plot_skin.data = [{
          'x': data['dates'],           # x-axis values (list of dates)
          'y': data['skin_scores'],     # y-axis values (list of integers)
          'type': 'scatter',            # plot type
          'mode': 'lines+markers',      # show both lines and points
          'name': 'Skin Condition',     # legend label (string)
          'line': {'color': '#8FBC8F', 'width': 3},   # dictionary for styling
          'marker': {'size': 10, 'color': '#6B8E6B'}  # dictionary for marker style
        }]

        # Configure layout for the skin condition plot.
        # Concept: dictionary; groups together multiple styling and axis options.
        self.plot_skin.layout = {
          'title': {
            'text': 'Skin Condition Trend (Last 30 Days)',
            'font': {'size': 18, 'color': '#5A7D5A'}
          },
          'xaxis': {'title': 'Date', 'gridcolor': '#E8F5E9'},
          'yaxis': {
            'title': 'Condition Score',
            'ticktext': ['Severe', 'Moderate', 'Mild', 'Clear'],
            'tickvals': [1, 2, 3, 4],   # integers mapped to text labels
            'gridcolor': '#E8F5E9'
          },
          'plot_bgcolor': '#F9FFF9',
          'paper_bgcolor': '#FFFFFF'
        }

        # Build the mood trend chart with different colours.
        # Concept: list of dictionaries; same structure, different data source.
        self.plot_mood.data = [{
          'x': data['dates'],
          'y': data['mood_scores'],
          'type': 'scatter',
          'mode': 'lines+markers',
          'name': 'Mood',
          'line': {'color': '#B19CD9', 'width': 3},
          'marker': {'size': 10, 'color': '#9370DB'}
        }]

        # Configure layout for the mood plot.
        # Concept: dictionary; sets up styling and axis labels.
        self.plot_mood.layout = {
          'title': {
            'text': 'Mood Trend (Last 30 Days)',
            'font': {'size': 18, 'color': '#7B68A8'}
          },
          'xaxis': {'title': 'Date', 'gridcolor': '#F3E5F5'},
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
        # If there is no data yet, keep plots empty and show a message.
        # Concept: else statement; handles alternative condition.
        self.plot_skin.data = []
        self.plot_mood.data = []
        alert("No entries yet. Add your first entry to see trends!")  # function call

    except Exception as e:
      # If something goes wrong (like the server not responding), show an alert.
      # Concept: try/except; handles runtime errors gracefully.
      alert(f"Error loading dashboard data: {e}")


  # This function loads summary statistics and displays them on labels.
  # Concept: function/method; works with server data and strings.
  def load_stats(self):
    """Load and display summary statistics"""
    try:
      # Call a server function that returns a dictionary of key metrics.
      # Concept: function call; retrieves structured data (dictionary).
      stats = anvil.server.call('get_stats_summary')

      # If stats exist, update each label with formatted text.
      # Concept: if statement; string interpolation using f-strings.
      if stats:
        self.label_total_entries.text = f"Total Entries: {stats['total_entries']}"
        self.label_streak.text = f"Current Streak: {stats['current_streak']} days"
        self.label_common_skin.text = f"Most Common Skin: {stats['most_common_skin']}"
        self.label_common_mood.text = f"Most Common Mood: {stats['most_common_mood']}"

    except Exception as e:
      # Handle any error gracefully and alert the user.
      # Concept: exception handling; improves user experience.
      alert(f"Error loading stats: {e}")


  # The next few functions handle button clicks to move between forms.
  # Concept: event handling; connects user actions (clicks) to app navigation.
  def button_new_entry_click(self, **event_args):
    # Opens the form where the user can add a new daily entry.
    # Concept: function call with string parameter; changes app screen.
    open_form('EntryForm')

  def button_history_click(self, **event_args):
    # Opens the history form to view previous entries.
    # Concept: function call; navigation logic.
    open_form('HistoryForm')

  def button_home_click(self, **event_args):
    # Returns to the main home screen.
    # Concept: function call; form navigation by name.
    open_form('MainForm')

  def button_1_click(self, **event_args):
    """This method is called when the button is clicked"""
    # This placeholder doesn’t do anything yet but keeps the event connected.
    # Concept: function stub; ready for future logic.
    pass
