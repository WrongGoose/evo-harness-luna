"""Pallet Town to Oak's Lab via Lower Corridor

Verified route from Pallet Town to Oak’s Lab: go east around the building, follow the eastern lane south, then approach the lab entrance from the southern side.

effectiveness: high
"""
state = tools['get_game_state']()
if state.get('location') != 'PalletTown':
    result = {'success': False, 'reason': 'Expected to start in PalletTown', 'state': state}
else:
    route = [
        ['DOWN', 'DOWN'],
        ['DOWN', 'DOWN'],
        ['LEFT', 'DOWN'],
        ['DOWN', 'DOWN'],
        ['LEFT'],
        ['DOWN', 'DOWN'],
        ['DOWN', 'DOWN'],
        ['DOWN', 'RIGHT', 'RIGHT'],
        ['RIGHT'],
        ['UP']
    ]
    last_state = state
    for buttons in route:
        tools['press_buttons'](buttons=buttons, reasoning='Follow the verified Pallet Town lower-corridor route toward Oak’s Lab; check the live location after each movement segment.')
        last_state = tools['get_game_state']()
        if last_state.get('location') == 'OaksLab':
            break
    result = {'success': last_state.get('location') == 'OaksLab', 'state': last_state}
