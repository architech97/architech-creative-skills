# Flows, states and the screen spec

## Flow first

Write each job as numbered steps with the screen, the user action and the tap count:

| Step | Screen | Action | Taps |
|---|---|---|---|
| 1 | Today | Tap "New visit" | 1 |
| 2 | New visit | Take photos | 3 |
| 3 | New visit | Dictate a note | 1 |
| 4 | New visit | Save | 1 |

Target: the main job in six taps or fewer, no typing where a choice or the camera will do, nothing lost if the app is closed mid-way (save drafts automatically).

## States every screen needs

| State | What it shows |
|---|---|
| Default | Real content at realistic lengths |
| Loading | Skeleton of the layout, not a lone spinner; content appears where the skeleton was |
| Empty | Why it's empty and the one action that fills it ("No visits yet. Log your first visit.") |
| Error | What went wrong in plain words, what the user can do, a retry; keep what they typed |
| Offline | What still works, what will sync later, a quiet indicator, never a blocking wall |
| Permission denied | Why the permission helps and how to enable it in Settings |

## Screen spec (for the checker)

```json
{
  "platform": "ios",
  "screens": [
    {
      "name": "New visit",
      "states": ["default", "loading", "empty", "error", "offline"],
      "elements": [
        {"id": "save", "role": "button", "primary": true, "width": 343, "height": 50, "text_size": 17, "fg": "#ffffff", "bg": "#795333"},
        {"id": "add-photo", "role": "button", "width": 44, "height": 44, "label": "Add photo"},
        {"id": "note", "role": "input", "width": 343, "height": 120, "text_size": 17, "fg": "#2a2420", "bg": "#ffffff"},
        {"id": "hint", "role": "text", "text_size": 13, "fg": "#6f5f57", "bg": "#f3eee6"}
      ]
    }
  ]
}
```

`python3 scripts/screen_spec_check.py spec.json` reports every failure with the screen and element. Sizes are in points (iOS) or dp (Android). Icon-only buttons need a `label` for screen readers; the checker flags them without one.
