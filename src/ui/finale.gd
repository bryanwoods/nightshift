extends Node2D
## The 100% ending. Tadzio writes NIGHT SHIFT across the sky with the flashlight, the words
## float up, and the sun rises into the next morning. Plays once (flag finale_seen).

const FONT := preload("res://assets/fonts/m6x11.ttf")
const WORD := "NIGHT SHIFT"
const S := 4
const GLYPHS := {
	"N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
	"I": ["###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
	"G": [".###.", "#....", "#....", "#.###", "#...#", "#...#", ".###."],
	"H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
	"T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
	"S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
	"F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
	" ": ["..", "..", "..", "..", "..", "..", ".."],
}
const WRITE := 6.0
const RISE := 1.6
const DAWN := 4.0

var _t: float = 0.0
var _cells: Array = []
var _width: float = 0.0
var _tadzio: Texture2D
var _sparks: Array = []
var _lit_count: int = 0
var _done: bool = false


func _ready() -> void:
	var path := "res://assets/sprites/tadzio_%s.png" % Game.outfit()
	_tadzio = load(path if ResourceLoader.exists(path) else "res://assets/sprites/tadzio.png")
	var x := 0.0
	for ch in WORD:
		var g: Array = GLYPHS[ch]
		for col in g[0].length():
			for row in g.size():
				if g[row][col] == "#":
					_cells.append(Vector2(x + col * S, row * S))
		x += (g[0].length() + 1) * S
	_width = x - S
	AudioBus.play_music("main_theme")
	RenderingServer.set_default_clear_color(Game.color("ink"))
	Game.fade_from(1.0)


func _process(dt: float) -> void:
	_t += dt
	var lit := clampi(int(_cells.size() * clampf((_t - 1.5) / WRITE, 0.0, 1.0)), 0, _cells.size())
	while _lit_count < lit:
		var p: Vector2 = _origin() + _cells[_lit_count]
		for i in 2:
			_sparks.append({"pos": p, "vel": Vector2.from_angle(randf() * TAU) * randf_range(10, 30), "life": 0.6})
		if _lit_count % 9 == 0:
			AudioBus.sfx("note", 0.8 + float(_lit_count) / _cells.size() * 0.8, -6.0)
		_lit_count += 1
	if _t >= 1.5 + WRITE and _t - dt < 1.5 + WRITE:
		AudioBus.sfx("satisfied")
		for i in 60:
			_sparks.append({"pos": _origin() + Vector2(randf() * _width, randf() * 21), "vel": Vector2.from_angle(randf() * TAU) * randf_range(20, 70), "life": 1.0})
	for s: Dictionary in _sparks.duplicate():
		s.life -= dt
		s.pos += s.vel * dt
		if s.life <= 0.0:
			_sparks.erase(s)
	var end := 1.5 + WRITE + RISE + DAWN
	if not _done and (_t > end or (_t > 2.0 and Input.is_action_just_pressed("confirm"))):
		_done = true
		await Game.fade_to(Game.color("white"), 1.0)
		Game.go_to_morning()
	queue_redraw()


func _origin() -> Vector2:
	var rise := ease(clampf((_t - 1.5 - WRITE) / RISE, 0.0, 1.0), 0.4)
	return Vector2(160.0 - _width / 2.0, lerpf(64.0, 22.0, rise))


func _dawn() -> float:
	return clampf((_t - 1.5 - WRITE - RISE * 0.5) / DAWN, 0.0, 1.0)


func _draw() -> void:
	var k := _dawn()
	var top := Game.color("ink").lerp(Game.color("sky"), k)
	var mid := Game.color("night").lerp(Game.color("blossom"), k)
	var low := Game.color("dusk").lerp(Game.color("butter"), k)
	for y in range(0, 180, 4):
		var f := y / 180.0
		draw_rect(Rect2(0, y, 320, 4), top.lerp(mid, f * 2.0) if f < 0.5 else mid.lerp(low, (f - 0.5) * 2.0))
	for i in 40:
		var sx := float((i * 97 + 13) % 316) + 2.0
		var sy := 6.0 + float((i * 53 + 7) % 110)
		var tw := (0.4 + 0.6 * absf(sin(_t * (1.0 + i % 5 * 0.4) + i))) * (1.0 - k)
		draw_rect(Rect2(sx, sy, 1, 1), Color(Game.color("moon"), tw))
	var sun_y := lerpf(200.0, 104.0, k)
	for i in 5:
		draw_circle(Vector2(240, sun_y), 22.0 - i * 3.0, Color(Game.color("butter"), 0.12 + k * 0.1))
	draw_circle(Vector2(240, sun_y), 10.0, Game.color("cream"))
	_town(k)
	var hand := Vector2(160, 142)
	var o := _origin()
	if _t > 1.0 and _t < 1.5 + WRITE + 0.3:
		var tip: Vector2 = o + _cells[mini(_lit_count, _cells.size() - 1)] + Vector2(1, 1)
		var side := (tip - hand).orthogonal().normalized()
		draw_colored_polygon(PackedVector2Array([hand - side, hand + side, tip + side * 6.0, tip - side * 6.0]), Color(Game.color("moon"), 0.18))
		draw_circle(tip, 5.0, Color(Game.color("moon"), 0.35))
	var glow := clampf((_t - 1.5 - WRITE) / RISE, 0.0, 1.0)
	for i in _lit_count:
		var p: Vector2 = o + _cells[i]
		draw_rect(Rect2(p - Vector2(2, 2), Vector2(S + 4, S + 4)), Color(Game.color("hush"), 0.12 + 0.2 * glow))
	for i in _lit_count:
		draw_rect(Rect2(o + _cells[i] + Vector2(2, 2), Vector2(S, S)), Color(Game.color("ink"), 0.6))
	var lit_set := {}
	for i in _lit_count:
		lit_set[_cells[i]] = true
	for i in _lit_count:
		var cell: Vector2 = _cells[i]
		var c := Game.color("moon").lerp(Game.color("hush"), glow)
		draw_rect(Rect2(o + cell, Vector2(S, S)), c)
		if not lit_set.has(cell - Vector2(0, S)):
			draw_rect(Rect2(o + cell, Vector2(S, 1)), Game.color("white").lerp(Game.color("blossom"), glow * 0.5))
	for s: Dictionary in _sparks:
		draw_rect(Rect2(s.pos, Vector2(1, 1)), Color(Game.color("moon"), clampf(s.life * 2.0, 0.0, 1.0)))
	draw_texture_rect_region(_tadzio, Rect2(152, 136, 16, 32), Rect2(0, 32, 16, 32))
	if k > 0.6:
		draw_string(FONT, Vector2(0, 72), Game.text("finale_morning"), HORIZONTAL_ALIGNMENT_CENTER, 320, 16, Color(Game.color("ink"), (k - 0.6) * 2.5))


func _town(k: float) -> void:
	var house := Game.color("night").lerp(Game.color("bark"), k * 0.6)
	var window := Game.color("lamp").lerp(Game.color("cream"), k)
	for i in 9:
		var x := i * 38.0 - 6.0
		var h := 26.0 + (i * 37) % 22
		draw_rect(Rect2(x, 168 - h, 34, h + 12), house)
		draw_colored_polygon(PackedVector2Array([Vector2(x - 2, 168 - h), Vector2(x + 17, 156 - h), Vector2(x + 36, 168 - h)]), house)
		if i % 2 == 0 and i != 4:
			draw_rect(Rect2(x + 8, 174 - h, 6, 6), window)
	draw_rect(Rect2(0, 166, 320, 14), Game.color("dusk").lerp(Game.color("leaf"), k * 0.7))
