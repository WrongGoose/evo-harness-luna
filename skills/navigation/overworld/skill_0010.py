"""Verified Short Overworld Movement

Runnable straight-line movement with live position checks. Uses direction and steps arguments; stops on unchanged position or map transition. Do not use when dialogue/battle is visibly active.

effectiveness: high
"""
direction=str(args.get('direction','UP')).upper()
if direction not in {'UP','DOWN','LEFT','RIGHT'}:
    result={'success':False,'error':'direction must be UP, DOWN, LEFT, or RIGHT'}
else:
    steps=max(1,min(int(args.get('steps',1)),10))
    current=tools['get_game_state']()
    start_pos=current.get('player_position')
    start_location=current.get('location')
    completed=0
    stopped_reason=None
    for _ in range(steps):
        before=tools['get_game_state']()
        bp=before.get('player_position'); bl=before.get('location')
        tools['press_buttons'](buttons=[direction],reasoning='Verified straight-line movement; check position after each tile.')
        after=tools['get_game_state']()
        ap=after.get('player_position'); al=after.get('location')
        if ap==bp:
            stopped_reason='Position unchanged; blocked or input not accepted'
            break
        completed+=1
        if al!=bl:
            stopped_reason='Map changed; stopped after transition'
            break
    final=tools['get_game_state'](); pos=final.get('player_position')
    result={'success':completed>0,'start_position':start_pos,'position':pos,'start_location':start_location,'location':final.get('location'),'steps_completed':completed,'stopped_reason':stopped_reason}
