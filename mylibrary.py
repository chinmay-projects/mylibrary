def txtextract(data):
  data_rows = []
  with open(data, 'r') as f:
    for line in f:
      line = line.strip()
      if not line or line.startswith('#') or line.startswith('='):
        continue
      try:
        row_values = [float(val) for val in line.split()]
        data_rows.append(row_values)
      except ValueError:
        continue
  data_arr = np.array(data_rows, dtype=float)
  return data_arr

def plot_data(x, y, c, d, e=None):
    plt.figure(figsize=(10, 6))

    plt.plot(x, y, 'r:', label=e)

    plt.xlabel(c)
    plt.ylabel(d)
    plt.legend()
    plt.grid()

    plt.show()
  
