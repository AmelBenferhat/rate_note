def rate_note(note:int)->str:
  if note == 17 or note ==18 or note ==19 or note ==20:
    return "excellent"
  if note == 14 or note ==15:
      return "very good"
  if note ==12 :
    return "good"
  if note ==8 or note ==9 :
      return"unsuccessful"
  return "accaptable"