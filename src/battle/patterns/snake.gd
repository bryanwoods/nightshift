extends Pattern
## Long Cat slithers through the box on a grid, turning toward you, and grows as it goes.
## Params: step (seconds per cell), cell (px), length (start), grow (cells added each second).

var _move: float = 0.0
var _dir := Vector2i.RIGHT
var _cells: Array[Vector2i] = []


func _init_pattern() -> void:
	var cell := float(params.get("cell", 8))
	var start := Vector2i(int(-half.x / cell) + 1, int(-half.y / cell) + 1)
	for i in int(params.get("length", 4)):
		_cells.append(start - Vector2i(i, 0))
	_sync()


func _sync() -> void:
	var cell := float(params.get("cell", 8))
	bullets.clear()
	for i in _cells.size():
		var b := Bullet.new()
		b.tex = "cat_head" if i == 0 else "cat_seg"
		b.radius = 3.5
		b.pos = (Vector2(_cells[i]) + Vector2(0.5, 0.5)) * cell
		bullets.append(b)


func step(dt: float, token: Vector2) -> void:
	t += dt
	_move += dt
	var every := float(params.get("step", 0.16))
	var cell := float(params.get("cell", 8))
	var want := int(params.get("length", 4)) + int(t * float(params.get("grow", 1.5)))
	while _move >= every:
		_move -= every
		var head := _cells[0]
		var d := token / cell - (Vector2(head) + Vector2(0.5, 0.5))
		var options: Array[Vector2i] = [Vector2i(signi(int(signf(d.x))), 0), Vector2i(0, signi(int(signf(d.y))))]
		if absf(d.y) > absf(d.x):
			options.reverse()
		options.append_array([_dir, Vector2i(_dir.y, -_dir.x), Vector2i(-_dir.y, _dir.x)])
		for o in options:
			var n: Vector2i = head + o
			if o != Vector2i.ZERO and o != -_dir and absf((n.x + 0.5) * cell) < half.x - 2.0 and absf((n.y + 0.5) * cell) < half.y - 2.0 and not n in _cells:
				_dir = o
				break
		_cells.push_front(head + _dir)
		while _cells.size() > want:
			_cells.pop_back()
	_sync()

