# Imports: bring in Anvil services and Python stdlib dates
# Concept: modules/imports; lets me use auth, tables, server calls, datetime tools.
import anvil.google.auth, anvil.google.drive, anvil.google.mail
from anvil.google.drive import app_files
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from datetime import datetime, timedelta


@anvil.server.callable
def add_skin_entry(date, skin_condition, mood, triggers, notes):
  # Get current user or stop if not logged in
  # Concept: variables + Boolean check; simple auth gate.
  user = anvil.users.get_user()
  if not user:
    raise Exception("User must be logged in")

  # Upsert: update if row exists for this user+date, else add new
  # Concept: conditional logic; dictionary-style row update.
  existing = app_tables.entries.get(user=user, date=date)
  if existing:
    existing.update(
      skin_condition=skin_condition,  # strings
      mood=mood,                      # strings
      triggers=triggers,              # string (comma-separated)
      notes=notes                     # string (free text)
    )
    return existing
  else:
    # New row with timestamp
    # Concept: function call with keyword parameters; data types include date/datetime/strings.
    return app_tables.entries.add_row(
      user=user,
      date=date,
      skin_condition=skin_condition,
      mood=mood,
      triggers=triggers,
      notes=notes,
      created_at=datetime.now()
    )


@anvil.server.callable
def get_user_entries(days=30):
  # Read: last N days of this user’s entries
  # Concept: parameters (default int), date arithmetic.
  user = anvil.users.get_user()
  if not user:
    return []

  start_date = datetime.now().date() - timedelta(days=days)
  # Query with ordering + filter
  # Concept: function call + query operators.
  entries = app_tables.entries.search(
    tables.order_by("date", ascending=False),
    user=user,
    date=q.greater_than_or_equal_to(start_date)
  )
  # Convert search result iterator to list
  # Concept: list()
  return list(entries)


@anvil.server.callable
def get_entry_by_date(date):
  # Fetch single row by composite keys
  # Concept: function with parameters; returns row or None.
  user = anvil.users.get_user()
  if not user:
    return None
  return app_tables.entries.get(user=user, date=date)


@anvil.server.callable
def delete_entry(entry_id):
  # Delete by row id, but only if it belongs to current user
  # Concept: access control via conditional logic.
  user = anvil.users.get_user()
  entry = app_tables.entries.get_by_id(entry_id)
  if entry and entry['user'] == user:
    entry.delete()        # side-effecting function call
    return True           # Boolean result
  return False


@anvil.server.callable
def get_dashboard_data(days=30):
  # Aggregate recent data for charts
  # Concept: parameters, loops, lists, dictionaries (maps), data transformation.
  user = anvil.users.get_user()
  if not user:
    return None

  start_date = datetime.now().date() - timedelta(days=days)
  entries = app_tables.entries.search(
    tables.order_by("date", ascending=True),
    user=user,
    date=q.greater_than_or_equal_to(start_date)
  )

  # Lists to feed plots (x/y arrays)
  dates, skin_scores, mood_scores = [], [], []

  # Mapping strings → integers for chart scoring
  # Concept: dictionaries as lookup tables.
  skin_map = {"Clear": 4, "Mild": 3, "Moderate": 2, "Severe": 1}
  mood_map = {"Happy": 4, "Neutral": 3, "Stressed": 2, "Sad": 1}

  for entry in entries:  # Concept: loop/iteration
    dates.append(entry['date'].strftime('%Y-%m-%d'))               # string formatting
    skin_scores.append(skin_map.get(entry['skin_condition'], 0))   # dict.get with default int
    mood_scores.append(mood_map.get(entry['mood'], 0))

  # Count triggers across entries (simple frequency dict)
  trigger_count = {}  # Concept: dictionary accumulation pattern.
  for entry in entries:
    if entry['triggers']:
      triggers = [t.strip() for t in entry['triggers'].split(',')]  # list comprehension + strings
      for trigger in triggers:
        if trigger:
          trigger_count[trigger] = trigger_count.get(trigger, 0) + 1

  # Return a single dictionary the client can read for charts
  # Concept: structured return; lists + dicts + ints.
  return {
    'dates': dates,
    'skin_scores': skin_scores,
    'mood_scores': mood_scores,
    'trigger_count': trigger_count,
    'total_entries': len(dates)
  }


@anvil.server.callable
def get_stats_summary():
  # Summary stats for dashboard cards
  # Concept: function; list processing; dict counting; while-loop for streak.
  user = anvil.users.get_user()
  if not user:
    return None

  all_entries = app_tables.entries.search(user=user)
  total = len(all_entries)

  if total == 0:
    # Early return with defaults
    # Concept: return dict with simple types.
    return {
      'total_entries': 0,
      'most_common_skin': 'N/A',
      'most_common_mood': 'N/A',
      'current_streak': 0
    }

  # Frequency maps for modes
  skin_counts, mood_counts = {}, {}

  for entry in all_entries:         # loop over rows
    skin = entry['skin_condition']  # strings
    mood = entry['mood']
    skin_counts[skin] = skin_counts.get(skin, 0) + 1
    mood_counts[mood] = mood_counts.get(mood, 0) + 1

  # Pick most common values
  # Concept: dict max by value (higher-order function).
  most_common_skin = max(skin_counts, key=skin_counts.get) if skin_counts else 'N/A'
  most_common_mood = max(mood_counts, key=mood_counts.get) if mood_counts else 'N/A'

  # Daily streak: walk backwards from today until a gap
  # Concept: while-loop + date arithmetic + conditional break.
  streak = 0
  current_date = datetime.now().date()
  while True:
    entry = app_tables.entries.get(user=user, date=current_date)
    if entry:
      streak += 1
      current_date -= timedelta(days=1)
    else:
      break

  return {
    'total_entries': total,                 # int
    'most_common_skin': most_common_skin,   # string
    'most_common_mood': most_common_mood,   # string
    'current_streak': streak                # int
  }
