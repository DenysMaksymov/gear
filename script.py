import FreeCAD as App
import FreeCADGui as Gui
import Part
import Draft
import numpy as np

# -------------------------------
# ПАРАМЕТРИ
# -------------------------------
i = 13       # передаточне число
dsh = 10     # діаметр шариків
Rout = 54    # зовнішній радіус профілю жорсткого колеса
D = 90       # зовнішній діаметр редуктора
u = 1        # кількість хвиль (не змінювати)
RESOLUTION = 600  # точок для профілю
THICKNESS = 10    # товщина витягування (мм)
WALL_THICKNESS = 6  # товщина зовнішньої стінки (мм)
# -------------------------------

# Обчислення
e = 0.2 * dsh
zg = (i+1)*u
zsh = i
Rin = Rout - 2*e
rsh = dsh/2
rd = Rin + e - dsh

theta = np.linspace(0, 2*np.pi, RESOLUTION)

S = np.sqrt((rsh + rd) ** 2 - np.power(e * np.sin(zg * theta), 2))
l = e * np.cos(zg * theta) + S
Xi = np.arctan2(e*zg*np.sin(zg*theta), S)

x = l*np.sin(theta) + rsh * np.sin(theta + Xi)
y = l*np.cos(theta) + rsh * np.cos(theta + Xi)

# Вершини внутрішнього профілю (хвилі)
inner_points = [App.Vector(float(px), float(py), 0) for px, py in zip(x, y)]

# Створюємо замкнену ламану внутрішнього контуру
doc = App.newDocument("WaveReducerWithWall")

inner_wire = Draft.makeWire(inner_points, closed=True)
doc.recompute()

# Створюємо зовнішній контур — коло радіусом на товщину більше за максимальний радіус профілю
max_radius = max(np.sqrt(x**2 + y**2))
outer_radius = max_radius + WALL_THICKNESS

circle_edge = Part.makeCircle(outer_radius, App.Vector(0,0,0))
outer_wire = Part.Wire(circle_edge)

# Створюємо Face з отвором — зовнішній контур мінус внутрішній
inner_shape = inner_wire.Shape
face = Part.Face(outer_wire, inner_shape)

# Екструдуємо (витягуємо) у 3D
solid = face.extrude(App.Vector(0, 0, THICKNESS))

# Додаємо у документ
part_obj = doc.addObject("Part::Feature", "WaveReducer")
part_obj.Shape = solid

doc.recompute()
Gui.activeDocument().activeView().viewAxonometric()
Gui.SendMsgToActiveView("ViewFit")
