extends Pattern
## Schools of fish swim across the box together in a wave. Each school comes from the other
## side, at a different height. Params: schools, size (fish in each), speed.

const KINDS: PackedStringArray = ["clown", "tang", "yellow"]


func _spawn() -> void:
	var schools := int(params.get("schools", 4))
	while spawned < schools and t >= 0.2 + spawned * duration * 0.75 / schools:
		var dir := 1.0 if spawned % 2 == 0 else -1.0
		var kind := KINDS[rng.randi() % KINDS.size()]
		var mid := rng.randf_range(-half.y * 0.6, half.y * 0.6)
		var size := int(params.get("size", 9))
		for i in size:
			var b := Bullet.new()
			b.tex = "fish_%s_%s" % [kind, "r" if dir > 0.0 else "l"]
			b.radius = 3.0
			b.pos = Vector2(-dir * (half.x + 8 + (i % 3) * 10 + (i / 3) * 12), mid + ((i % 3) - 1) * 9)
			b.vel = Vector2(dir * float(params.get("speed", 46)), 0)
			b.steer = rng.randf_range(0.0, TAU)
			b.gap_center = b.pos.y
			bullets.append(b)
		spawned += 1


func _steer(b: Bullet, _dt: float, _token: Vector2) -> void:
	b.pos.y = b.gap_center + sin(t * 2.5 + b.pos.x * 0.04) * 10.0


func _gone(b: Bullet) -> bool:
	return absf(b.pos.x) > half.x + 60.0 or (b.vel.x > 0.0 and b.pos.x > half.x + 10.0) or (b.vel.x < 0.0 and b.pos.x < -half.x - 10.0)
