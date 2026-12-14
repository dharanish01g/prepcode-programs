def fn_rec(data):
    if len(data) <= 1:
        return data
    
    return fn_rec(data[1:]) + [data[0]]

data = ["h", "e", "l", "l", "o"]
op = fn_rec(data)
print(op)