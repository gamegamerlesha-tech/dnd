import xml.etree.ElementTree as ET

file = ET.Element("mxfile")
diagram = ET.SubElement(file, "diagram", name="ER DnD")
model = ET.SubElement(diagram, "mxGraphModel")
root = ET.SubElement(model, "root")

ET.SubElement(root, "mxCell", id="0")
ET.SubElement(root, "mxCell", id="1", parent="0")


def table(id, name, fields, x, y):
    text = name + "\n────────────\n" + "\n".join(fields)

    cell = ET.SubElement(
        root, "mxCell",
        id=id,
        value=text,
        style="rounded=0;whiteSpace=wrap;html=0;align=left;spacing=10;",
        vertex="1",
        parent="1"
    )

    ET.SubElement(
        cell, "mxGeometry",
        x=str(x), y=str(y),
        width="230",
        height=str(55 + len(fields) * 22),
        attrib={"as": "geometry"}
    )


def link(id, source, target):
    cell = ET.SubElement(
        root, "mxCell",
        id=id,
        value="1:N",
        source=source,
        target=target,
        edge="1",
        parent="1",
        style="edgeStyle=orthogonalEdgeStyle;endArrow=ERmany;startArrow=ERone;"
    )

    ET.SubElement(
        cell, "mxGeometry",
        relative="1",
        attrib={"as": "geometry"}
    )


table("2", "Игрок", [
    "PK ID игрока",
    "Имя"
], 40, 40)

table("3", "Персонаж", [
    "PK ID персонажа",
    "Название",
    "Описание"
], 380, 40)

table("4", "Игровая сессия", [
    "PK ID сессии",
    "FK ID игрока",
    "FK ID персонажа",
    "ХП",
    "МП",
    "Удача",
    "Текущий шаг"
], 40, 240)

table("5", "Способность", [
    "PK ID способности",
    "FK ID персонажа",
    "Название",
    "Эффект",
    "Перезарядка"
], 380, 240)

table("6", "Действие", [
    "PK ID действия",
    "FK ID сессии",
    "Номер шага",
    "Выбор игрока",
    "Результат кубика",
    "Модификатор",
    "Результат действия"
], 40, 550)

table("7", "Достижение", [
    "PK ID достижения",
    "Название",
    "Условие"
], 720, 40)

table("8", "Достижения игрока", [
    "PK ID записи",
    "FK ID игрока",
    "FK ID достижения"
], 720, 240)

link("9", "2", "4")
link("10", "3", "4")
link("11", "3", "5")
link("12", "4", "6")
link("13", "2", "8")
link("14", "7", "8")

ET.ElementTree(file).write(
    "DnD_ER.drawio",
    encoding="utf-8",
    xml_declaration=True
)

print("ER-диаграмма создана")