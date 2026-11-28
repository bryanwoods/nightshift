extends Pattern
## Pancakes slide in from the sides and stack up from the floor of the box, each one a little
## higher, squeezing you toward the top. Then the stack topples away. Params: count, height
## (px of each pancake), speed, color.


func token_start() -> Vector2:
	return Vector2(0, -half.y * 0.6)


func _spawn() -> void:
	var count := int(params.get("count", 6))
	var h := float(params.get("height", 8))
	while spawned < count and t >= 0.3 + spawned * duration * 0.7 / count:
		var b := Bullet.new()
		b.kind = Kind.BLOCK
		var side := -1.0 if spawned % 2 == 0 else 1.0
		b.width = half.x * 2.0 * rng.randf_range(0.55, 0.8)
		b.radius = h / 2.0
		b.pos = Vector2(side * (half.x + 8.0), half.y - h / 2.0 - spawned * h)
		b.vel = Vector2(-side * float(params.get("speed", 110)), 0)
		b.gap_center = side * rng.randf_range(0.0, half.x - b.width / 2.0)
		bullets.append(b)
		spawned += 1


func _steer(b: Bullet, _dt: float, _token: Vector2) -> void:
	if b.vel.x != 0.0 and signf(b.gap_center - b.pos.x) != signf(b.vel.x):
		b.pos.x = b.gap_center
		b.vel = Vector2.ZERO
		AudioBus.sfx("a_stack_drop", 1.0, -6.0)
	if t > duration - 0.8:
		b.vel.y = 140.0
