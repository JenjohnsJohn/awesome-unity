def move_towards(current, target, speed, delta):
    if speed < 0 or delta < 0: raise ValueError("speed and delta must be nonnegative")
    distance=target-current
    step=speed*delta
    if abs(distance)<=step:return target
    return current+(step if distance>0 else -step)
