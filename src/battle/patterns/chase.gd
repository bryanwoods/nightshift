extends Pattern
## Shadow puffs from Moth Maze hunt you, but like in the maze they only move up, down, left
## or right, and they only turn every so often. Params: count, speed, turn (seconds between
## turns), sprite.


func _spawn() -> void:
	var count := int(params.get("count", 4))
	while spawned < count and t >= spawned * 1.2:
		var b := Bullet.new()
		b.tex = str(params.get("sprite", "shadow_puff"))
		b.radius = 3.5
		var corner: Vector2 = [Vector2(-1, -1), Vector2(1, -1), Vector2(1, 1), Vector2(-1, 1)][spawned % 4]
		b.pos = corner * (half - Vector2(5, 5))
		b.gap = 0.0
		bullets.append(b)
		spawned += 1


func _steer(b: Bullet, dt: float, token: Vector2) -> void:
	b.gap -= dt
	if b.gap > 0.0 and absf(b.pos.x) < half.x - 3.0 and absf(b.pos.y) < half.y - 3.0:
		return
	b.gap = float(params.get("turn", 0.6)) * rng.randf_range(0.7, 1.3)
	var d := token - b.pos
	var speed := float(params.get("speed", 34))
	if rng.randf() < 0.2:
		d = Vector2(d.y, -d.x)
	b.vel = Vector2(signf(d.x) * speed, 0) if absf(d.x) > absf(d.y) else Vector2(0, signf(d.y) * speed)
	b.pos = b.pos.clamp(-half + Vector2(4, 4), half - Vector2(4, 4))
