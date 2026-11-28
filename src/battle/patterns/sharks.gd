extends Pattern
## Sharks sweep across the box, each in its own lane. A fin cuts the edge of the box first so you
## know where one is coming. Params: count, speed.


func _spawn() -> void:
	var count := int(params.get("count", 7))
	while spawned < count and t >= 0.2 + spawned * duration * 0.8 / count:
		var dir := 1.0 if rng.randf() < 0.5 else -1.0
		var b := Bullet.new()
		b.tex = "shark_r" if dir > 0.0 else "shark_l"
		b.radius = 6.0
		b.pos = Vector2(-dir * (half.x + 14), rng.randf_range(-half.y + 8, half.y - 8))
		b.vel = Vector2(dir * float(params.get("speed", 80)) * rng.randf_range(0.9, 1.2), 0)
		b.gap = -0.6
		b.gap_center = 0.0
		bullets.append(b)
		spawned += 1


func _steer(b: Bullet, dt: float, _token: Vector2) -> void:
	if b.gap < 0.0:
		b.gap_center += dt
		if b.gap_center < -b.gap:
			b.pos -= b.vel * dt
			return
		b.gap = 0.0
	b.pos.y += sin(t * 4.0 + b.pos.x * 0.05) * 6.0 * dt


func _gone(b: Bullet) -> bool:
	return (b.vel.x > 0.0 and b.pos.x > half.x + 16.0) or (b.vel.x < 0.0 and b.pos.x < -half.x - 16.0)
