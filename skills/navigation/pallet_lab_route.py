"""Pallet Town to Oak's Lab entrance

From the central Pallet Town path, navigate around the wall to the tile south of Oak's Lab door, then enter it. Verify positions after each movement.

effectiveness: medium
"""
# Verified-safe waypoint route for this current Pallet Town layout: head to (9,12), then across to (12,12).
route=[('LEFT',1),('DOWN',9),('RIGHT',3)]
for direction,count in route:
    for _ in range(count):
        before=tools['get_game_state']().get('player_position',{})
        start=(before.get('x'),before.get('y'))
        tools['press_buttons'](buttons=[direction],reasoning=f'Pallet Town lab route: {direction} from {start}')
        after=tools['get_game_state']().get('player_position',{})
        end=(after.get('x'),after.get('y'))
        if end==start:
            result={'success':False,'blocked_at':start,'direction':direction,'position':end}
            break
    if 'result' in locals() and not result.get('success',True): break
else:
    result={'success':True,'position':end,'target':(12,12)}
