keys = key.get_pressed()
   if keys[K_w] and not lose: player_rect.y -= 15
   if keys[K_s] and not lose: player_rect.y += 15
   if keys[K_r] and lose:
       lose = False
       score = 0
       pies = generate_pipes(150)
       player_rect.y = window_size[1]//2-100
       y_vel = 2
   if player_rect.y >= window_size[1] - player_rect.h: lose = True
   if lose:
       player_rect.y += y_vel
       y_vel *= 1.1