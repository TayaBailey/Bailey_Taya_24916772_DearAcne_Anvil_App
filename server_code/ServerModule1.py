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
  user = anvil.users.get_user()
  if not user:
    raise Exception("User must be logged in")

  existing = app_tables.skin_entries.get(user=user, date=date)
  if existing:
    existing.update(
      skin_condition=skin_condition,
      mood=mood,
      triggers=triggers,
      notes=notes
    )
    return existing
  else:
    return app_tables.skin_entries.add_row(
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
  user = anvil.users.get_user()
  if not user:
    return []

  start_date = datetime.now().date() - timedelta(days=days)
  entries = app_tables.skin_entries.search(
    tables.order_by("date", ascending=False),
    user=user,
    date=q.greater_than_or_equal_to(start_date)
  )
  return list(entries)

@anvil.server.callable
def get_entry_by_date(date):
  user = anvil.users.get_user()
  if not user:
    return None
  return app_tables.skin_entries.get(user=user, date=date)

@anvil.server.callable
def delete_entry(entry_id):
  user = anvil.users.get_user()
  entry = app_tables.skin_entries.get_by_id(entry_id)
  if entry and entry['user'] == user:
    entry.delete()
    return True
  return False

@anvil.server.callable
def get_dashboard_data(days=30):
  user = anvil.users.get_user()
  if not user:
    return None

  start_date = datetime.now().date() - timedelta(days=days)
  entries = app_tables.skin_entries.search(
    tables.order_by("date", ascending=True),
    user=user,
    date=q.greater_than_or_equal_to(start_date)
  )

  dates = []
  skin_scores = []
  mood_scores = []
  skin_map = {"Clear": 4, "Mild": 3, "Moderate": 2, "Severe": 1}
  mood_map = {"Happy": 4, "Neutral": 3, "Stressed": 2, "Sad": 1}

  for entry in entries:
    dates.append(entry['date'].strftime('%Y-%m-%d'))
    skin_scores.append(skin_map.get(entry['skin_condition'], 0))
    mood_scores.append(mood_map.get(entry['mood'], 0))

  trigger_count = {}
  for entry in entries:
    if entry['triggers']:
      triggers = [t.strip() for t in entry['triggers'].split(',')]
      for trigger in triggers:
        if trigger:
          trigger_count[trigger] = trigger_count.get(trigger, 0) + 1

  return {
    'dates': dates,
    'skin_scores': skin_scores,
    'mood_scores': mood_scores,
    'trigger_count': trigger_count,
    'total_entries': len(dates)
  }

@anvil.server.callable
def get_stats_summary():
  user = anvil.users.get_user()
  if not user:
    return None

  all_entries = app_tables.skin_entries.search(user=user)
  total = len(all_entries)

  if total == 0:
    return {
      'total_entries': 0,
      'most_common_skin': 'N/A',
      'most_common_mood': 'N/A',
      'current_streak': 0
    }

  skin_counts = {}
  mood_counts = {}
  for entry in all_entries:
    skin = entry['skin_condition']
    mood = entry['mood']
    skin_counts[skin] = skin_counts.get(skin, 0) + 1
    mood_counts[mood] = mood_counts.get(mood, 0) + 1

  most_common_skin = max(skin_counts, key=skin_counts.get) if skin_counts else 'N/A'
  most_common_mood = max(mood_counts, key=mood_counts.get) if mood_counts else 'N/A'

  streak = 0
  current_date = datetime.now().date()
  while True:
    entry = app_tables.skin_entries.get(user=user, date=current_date)
    if entry:
      streak += 1
      current_date -= timedelta(days=1)
    else:
      break

  return {
    'total_entries': total,
    'most_common_skin': most_common_skin,
    'most_common_mood': most_common_mood,
    'current_streak': streak
  }