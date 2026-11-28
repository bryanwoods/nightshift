extends Pattern
## Jellyfish pulse up from the bottom of the box, drifting side to side. Params: count, speed.


func _spawn() -> void:
	var count := int(params.get("count", 9))
	while spawned < count and t >= spawned * duration * 0.75 / count:
		var b := Bullet.new()
		b.tex = "jelly"
		b.radius = 4.0
		b.pos = Vector2(rng.randf_range(-half.x + 6, half.x - 6), half.y + 8)
		b.steer = rng.randf_range(0.0, TAU)
		bullets.append(b)
		spawned += 1


func _steer(b: Bullet, _dt: float, _token: Vector2) -> void:
	var pulse := maxf(0.0, sin(t * 4.0 + b.steer))
	b.vel = Vector2(sin(t * 1.3 + b.steer) * 10.0, -float(params.get("speed", 22)) * (0.4 + 1.6 * pulse))
