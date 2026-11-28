extends Pattern
## Pufferfish drift into the box, puff up, then burst into a ring of spines. Params: count,
## spines (in each burst), speed (of the spines).


func _spawn() -> void:
	var count := int(params.get("count", 5))
	while spawned < count and t >= 0.3 + spawned * duration * 0.7 / count:
		var b := Bullet.new()
		b.tex = "puffer"
		b.radius = 4.0
		var side := -1.0 if spawned % 2 == 0 else 1.0
		b.pos = Vector2(side * (half.x + 6), rng.randf_range(-half.y * 0.6, half.y * 0.6))
		b.vel = Vector2(-side * 30.0, 0)
		b.gap_center = rng.randf_range(-half.x * 0.5, half.x * 0.5)
		b.gap = 0.0
		bullets.append(b)
		spawned += 1


func _steer(b: Bullet, dt: float, _token: Vector2) -> void:
	if b.tex == "puffer" and signf(b.gap_center - b.pos.x) != signf(b.vel.x):
		b.vel = Vector2.ZERO
		b.tex = "puffer_big"
		b.radius = 5.0
		AudioBus.sfx("a_moon_boing", 0.6, -4.0)
	if b.tex == "puffer_big":
		b.gap += dt


func step(dt: float, token: Vector2) -> void:
	super(dt, token)
	for b: Bullet in bullets.duplicate():
		if b.tex == "puffer_big" and b.gap > 0.9:
			b.alive = false
			AudioBus.sfx("a_moon_pop", 0.7)
			var n := int(params.get("spines", 8))
			for i in n:
				var s := Bullet.new()
				s.tex = "spine"
				s.radius = 2.0
				s.pos = b.pos
				s.vel = Vector2.from_angle(TAU * i / n + rng.randf() * 0.3) * float(params.get("speed", 55))
				bullets.append(s)
	bullets.assign(bullets.filter(func(b: Bullet) -> bool: return b.alive))
