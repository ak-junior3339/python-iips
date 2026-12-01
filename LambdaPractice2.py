d = {
'P101': {'item_name': 'Pencil', 'category': 'Stationary', 'unit_price': '5', 'stock': '50', 'reorder_level': '20'}, 
'P102': {'item_name': 'Pen', 'category': 'Stationary', 'unit_price': '10', 'stock': '100', 'reorder_level': '30'}, 
'H101': {'item_name': 'Screw', 'category': 'Hardware', 'unit_price': '3', 'stock': '1000', 'reorder_level': '300'}, 
'H102': {'item_name': 'Hammer', 'category': 'Hardware', 'unit_price': '500', 'stock': '100', 'reorder_level': '20'}
}

print(d)
print(sorted(d,key=lambda x : int(d[x]["unit_price"]),reverse = True))