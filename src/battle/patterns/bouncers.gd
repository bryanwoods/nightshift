extends Pattern
## Moons from Moon Bounce bounce around the box, off every wall. A new moon joins every few
## seconds. Params: count, speed, sprite.


func _spawn() -> void:
	var count := int(params.get("count", 4))
	while spawned < count and t >= spawned * duration * 0.6 / count:
		var b := Bullet.new()
		b.tex = str(params.get("sprite", "moon_ball"))
		b.radius = 3.5
		b.pos = Vector2(rng.randf_range(-half.x * 0.7, half.x * 0.7), -half.y + 5)
		b.vel = Vector2.from_angle(rng.randf_range(0.4, PI - 0.4)) * float(params.get("speed", 55))
		bullets.append(b)
		spawned += 1


func _steer(b: Bullet, _dt: float, _token: Vector2) -> void:
	if absf(b.pos.x) > half.x - 4.0:
		b.vel.x = -absf(b.vel.x) * signf(b.pos.x)
	if absf(b.pos.y) > half.y - 4.0:
		b.vel.y = -absf(b.vel.y) * signf(b.pos.y)
