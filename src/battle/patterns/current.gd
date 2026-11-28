extends Pattern
## A strong current pushes you sideways, switching direction every two seconds, while bubbles
## rise from the floor. Params: count (bubbles), push (px/s the current pushes).


func _spawn() -> void:
	pull = Vector2(float(params.get("push", 40)) * (1.0 if int(t / 2.0) % 2 == 0 else -1.0), 0)
	var count := int(params.get("count", 22))
	while spawned < count and t >= spawned * duration * 0.8 / count:
		var b := Bullet.new()
		b.tex = "bubble"
		b.radius = 3.0
		b.pos = Vector2(rng.randf_range(-half.x + 4, half.x - 4), half.y + 6)
		b.vel = Vector2(0, -rng.randf_range(40, 60))
		b.steer = rng.randf_range(0.0, TAU)
		bullets.append(b)
		spawned += 1


func _steer(b: Bullet, _dt: float, _token: Vector2) -> void:
	b.vel.x = pull.x * 0.6 + sin(t * 3.0 + b.steer) * 8.0
