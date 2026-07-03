def tuple_to_dict(test_tup):
  res = dict(test_tup[idx : idx + 2] for idx in range(1, len(test_tup), 2))
  return (res) 