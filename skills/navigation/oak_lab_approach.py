"""Approach Oak in lab

From current Oak's Lab entrance-side corridor, follow verified open corridor around divider to stand immediately south of Oak at (5,3). Reads position each move and stops if blocked.

effectiveness: medium
"""
route=[('UP',3),('LEFT',1),('UP',5)]
for direction,count in route:
    for i in range(count):
        s=tools['get_game_state'](); p=s.get('player_position',{}); start=(p.get('x'),p.get('y'))
        tools['press_buttons'](buttons=[direction],reasoning=f'Approach Oak: {direction} from {start}')
        s2=tools['get_game_state'](); p2=s2.get('player_position',{}); end=(p2.get('x'),p2.get('y'))
        if end==start:
            result={'success':False,'blocked':start,'direction':direction}; break
    if 'result' in locals() and not result.get('success',True): break
else:
    result={'success':True,'position':end,'target':(5,3)}
