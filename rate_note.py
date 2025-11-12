def rate_note(note:int)->str:
  if note == 17:
    return "excellent"
  if note == 14 or note ==15:
      return "very good"
  if note ==12 :
    return "good"
  if note ==8 or note ==9 :
      return"unsuccessful"
  return "accaptable"