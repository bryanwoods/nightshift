extends ArcadeGame
## The claw machine: one try. Slide the claw over a plush toy and drop it. The claw is weak,
## so even a good grab can slip on the way to the chute.

const TOP := 34.0
const FLOOR := 140.0
const CHUTE := 42.0
const GRAB := 10.0
const TOYS := [["plush_moth", "lilac"], ["plush_frog", "wake"], ["plush_star", "lamp"], ["plush_blob", "ember"],
	["plush_wick", "fog"], ["plush_cat", "honey"], ["plush_cloud", "froth"], ["plush_coin", "straw"]]

var x: float
var y: float
var state: String
var held: int
var toys: Array
var clock: float
var wait: float


func reset() -> void:
	one_try = true
	x = 160.0
	y = TOP
	state = "aim"
	held = -1
	wait = 0.0
	toys = []
	var kinds := range(TOYS.size()) + range(TOYS.size())
	kinds.shuffle()
	for i in kinds.size():
		var row := i % 2
		toys.append({"kind": kinds[i], "x": 76.0 + (i / 2) * 27.0 + row * 13.0 + rng.randf_range(-3, 3), "y": FLOOR - row * 11.0 - rng.randf_range(0, 3)})
	toys.sort_custom(func(a: Dictionary, b: Dictionary) -> bool: return a.y > b.y)


func step(dt: float) -> bool:
	clock += dt
	match state:
		"aim":
			x = clampf(x + Input.get_axis("move_left", "move_right") * 60.0 * dt, 70.0, 290.0)
			if Input.is_action_just_pressed("confirm"):
				state = "drop"
				AudioBus.sfx("a_coin", 0.7)
		"drop":
			y += 70.0 * dt
			var hit := _toy_under()
			if y >= FLOOR - 10.0 or (hit >= 0 and y >= toys[hit].y - 12.0):
				state = "lift"
				if hit >= 0 and absf(toys[hit].x - x) < GRAB and rng.randf() < 0.85:
					held = hit
					AudioBus.sfx("a_moon_boing", 0.8)
				else:
					AudioBus.sfx("a_catch_miss")
		"lift":
			y -= 50.0 * dt
			if held >= 0:
				toys[held].x = x
				toys[held].y = y + 12.0
				if y < 90.0 and toys[held].has("slip") == false:
					toys[held]["slip"] = true
					if rng.randf() < 0.15:
						_drop_toy()
			if y <= TOP:
				y = TOP
				state = "carry"
		"carry":
			x = move_toward(x, CHUTE, 70.0 * dt)
			if held >= 0:
				toys[held].x = x
			if x <= CHUTE:
				state = "end"
				wait = 1.0
				if held >= 0:
					var t: Array = TOYS[toys[held].kind]
					prize = t[0]
					message = Game.text("claw_won").replace("{toy}", Game.item_name(t[0]))
					burst(Vector2(CHUTE, 150), t[1], 30, 90.0, 60.0)
					blink("lamp", 0.4)
					AudioBus.sfx("a_catch_moon")
				else:
					message = Game.text("claw_lost")
					AudioBus.sfx("a_over")
		"end":
			wait -= dt
			return wait > 0.0
	return true


func _toy_under() -> int:
	var best := -1
	for i in toys.size():
		if absf(toys[i].x - x) < 12.0 and (best < 0 or toys[i].y < toys[best].y):
			best = i
	return best


func _drop_toy() -> void:
	popup(Vector2(x, y + 10), Game.text("claw_slip"), "hush")
	jolt(2.0)
	AudioBus.sfx("a_catch_wax")
	toys[held].y = FLOOR
	held = -1


func draw(c: CanvasItem) -> void:
	sky(c, col("night"), col("ink"))
	var glass := Rect2(60, 24, 240, 130)
	c.draw_rect(glass, col("dusk", 0.6))
	for i in 6:
		c.draw_line(Vector2(70 + i * 40, 24), Vector2(60 + i * 40, 154), col("froth", 0.06), 6.0)
	c.draw_rect(Rect2(24, 24, 36, 130), col("slate"))
	c.draw_rect(Rect2(28, 120, 28, 34), col("ink"))
	c.draw_string(FONT, Vector2(24, 116), Game.text("claw_chute"), HORIZONTAL_ALIGNMENT_CENTER, 36, 16, col("lamp"))
	c.draw_rect(Rect2(60, FLOOR + 4, 240, 10), col("violet", 0.6))
	var aimed := _toy_under() if state == "aim" else -1
	if aimed >= 0 and absf(toys[aimed].x - x) >= GRAB:
		aimed = -1
	if state == "aim":
		var yy := TOP + 8.0
		while yy < FLOOR:
			c.draw_rect(Rect2(x - 0.5, yy, 1, 3), col("wake" if aimed >= 0 else "fog", 0.6))
			yy += 6.0
	for i in toys.size():
		var t: Dictionary = toys[i]
		if i == aimed:
			glow(c, Vector2(t.x, t.y), 14.0 + sin(clock * 8.0) * 2.0, col("wake"), 0.6)
		_toy(c, Vector2(t.x, t.y), t.kind)
	c.draw_rect(Rect2(24, 26, 276, 3), col("fog"))
	c.draw_line(Vector2(x, 28), Vector2(x, y), col("fog"), 1.0)
	var open := 0.0 if held >= 0 or state == "lift" or state == "carry" else 3.0
	c.draw_rect(Rect2(x - 5, y - 3, 10, 5), col("slate"))
	c.draw_rect(Rect2(x - 4, y - 3, 8, 1), col("moon"))
	for s: float in [-1.0, 1.0]:
		var hinge := Vector2(x + s * 4.0, y + 2.0)
		c.draw_line(hinge, hinge + Vector2(s * (3.0 + open), 6.0), col("fog"), 2.0)
		c.draw_line(hinge + Vector2(s * (3.0 + open), 6.0), hinge + Vector2(s * (1.0 + open * 0.5), 10.0), col("fog"), 2.0)
	c.draw_rect(glass, col("lamp"), false)
	if state == "aim":
		c.draw_string(FONT, Vector2(0, 172), Game.text("arcade_claw_how"), HORIZONTAL_ALIGNMENT_CENTER, 320, 16, col("fog", 0.6 + 0.4 * absf(sin(clock * 3.0))))


func _toy(c: CanvasItem, p: Vector2, kind: int) -> void:
	var tint: String = TOYS[kind][1]
	var id: String = TOYS[kind][0]
	glow(c, p, 10.0, col(tint), 0.25)
	match id:
		"plush_star":
			var pts := PackedVector2Array()
			for i in 10:
				pts.append(p + Vector2.from_angle(-PI / 2.0 + i * PI / 5.0) * (8.0 if i % 2 == 0 else 3.8))
			c.draw_colored_polygon(pts, col(tint))
		"plush_cloud":
			for o: Vector2 in [Vector2(-4, 1), Vector2(4, 1), Vector2(0, -2), Vector2(-1, 3), Vector2(3, 3)]:
				c.draw_circle(p + o, 4.5, col(tint))
		"plush_coin":
			c.draw_circle(p, 7.0, col("honey"))
			c.draw_circle(p, 5.5, col(tint))
			c.draw_rect(Rect2(p + Vector2(-0.5, -3), Vector2(1, 6)), col("honey"))
		"plush_blob":
			c.draw_circle(p + Vector2(0, 1), 7.0, col(tint))
			c.draw_rect(Rect2(p + Vector2(-7, 1), Vector2(14, 6)), col(tint))
			c.draw_circle(p + Vector2(-3, -3), 2.0, col("lamp"))
		_:
			c.draw_circle(p, 7.0, col(tint))
			var ear := 2.5 if id != "plush_cat" else 3.0
			for s: float in [-1.0, 1.0]:
				if id == "plush_cat":
					c.draw_colored_polygon(PackedVector2Array([p + Vector2(s * 7, -3), p + Vector2(s * 2, -5), p + Vector2(s * 6, -10)]), col(tint))
				elif id == "plush_moth":
					c.draw_circle(p + Vector2(s * 7, -1), 4.0, col("blossom", 0.9))
				elif id != "plush_wick":
					c.draw_circle(p + Vector2(s * 5, -6), ear, col(tint))
	if id == "plush_wick":
		c.draw_colored_polygon(PackedVector2Array([p + Vector2(-3, -6), p + Vector2(0, -13 + sin(clock * 10.0)), p + Vector2(3, -6)]), col("lamp"))
		c.draw_circle(p + Vector2(0, -7), 1.5, col("moon"))
	if id == "plush_cat":
		for s: float in [-1.0, 1.0]:
			c.draw_line(p + Vector2(s * 3, 2), p + Vector2(s * 9, 1), col("moon", 0.6))
	if id != "plush_coin":
		c.draw_circle(p + Vector2(-2, -2), 2.0, col("moon", 0.4))
		c.draw_rect(Rect2(p + Vector2(-3, -1), Vector2(1, 2)), col("ink"))
		c.draw_rect(Rect2(p + Vector2(2, -1), Vector2(1, 2)), col("ink"))
		c.draw_rect(Rect2(p + Vector2(-1, 2), Vector2(2, 1)), col("blossom"))
