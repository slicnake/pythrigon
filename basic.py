import xml.etree.ElementTree as ET

def convert_iter(iter:list|tuple|set|dict) -> str:
    """
converts iterator to string

Parameters
----------
iter : iterator
    iterator to convert into string 

Returns
-------
str
    string with whitespace separated values
    """
    return " ".join([str(item) for item in iter])

class Document(ET.ElementTree):
    """
SVG document

Methods
-------
getroot()
    Return root element of this tree
write(file_or_filename: _file_or_filename, encoding: Optional[str]=..., xml_declaration: Optional[bool]=..., default_namespace: Optional[_str_argument_type]=..., method: Optional[str]=..., *, short_empty_elements: bool=...)
    Write element tree to a file as XML
findtext(path: _str_argument_type, default: None=..., namespaces: Optional[Dict[_str_argument_type, _str_argument_type]]=...)
    Find first matching element by tag name or path
find(path: _str_argument_type, namespaces: Optional[Dict[_str_argument_type, _str_argument_type]]=...)
    Find first matching element by tag name or path
findall(path: _str_argument_type, namespaces: Optional[Dict[_str_argument_type, _str_argument_type]]=...)
    Find all matching subelements by tag name or path
iter(tag: Optional[_str_argument_type]=...)
    Create and return tree iterator for the root element
iterfind(path: _str_argument_type, namespaces: Optional[Dict[_str_argument_type, _str_argument_type]]=...)
    Find all matching subelements by tag name or path
parse(source: _file_or_filename, parser: Optional[XMLParser]=...)
    Load external XML document into element tree
dump()
    Write element tree or element structure to sys.stdout
    """
    def __init__(self, root:ET.Element, file:str|None=None):
        super().__init__(root, file)

    def dump(self) -> None:
        "Write elements tree or element structure from document to sys.stdout"
        ET.dump(self.getroot())

def gen_root(width:int|None=None, height:int|None=None, viewbox:list|tuple|None=None, version:int|None=None, x:int|None=None, y:int|None=None, baseProfile:str|None=None, **additional) -> ET.Element:
    """
generate root of SVG document

Parameters
----------
width : int or None, optional 
    width of the document
height : int or None, optional
    height of the document
viewbox : list of ints or None, optional 
    dimensions that this document will be working on
version : int or None, optional
    SVG version
x, y : int or None, optional
    displayed coordinates of the SVG container
baseProfile : string or None, optional
    minimum SVG lang profile that the document requires
**additional
    additional attributes

Returns
-------
Element
    this document **root element**
    """
    svg_attrib = {"xmlns":"http://www.w3.org/2000/svg"}
    if width is not None: svg_attrib["width"] = str(width)
    if height is not None: svg_attrib["height"] = str(height)
    if viewbox is not None: svg_attrib["viewbox"] = convert_iter(viewbox)
    if version is not None: svg_attrib["version"] = str(version)
    if x is not None: svg_attrib["x"] = str(x)
    if y is not None: svg_attrib["y"] = str(y)
    if baseProfile is not None: svg_attrib["baseProfile"] = str(baseProfile)
    for key, value in additional.items(): svg_attrib[key] = str(value) if type(value) in (int, float, bool) else convert_iter(value)
    svg = ET.Element("svg", **svg_attrib)
    return svg

def draw_rect(parent:ET.Element|Document, x:int, y:int, width:int, height:int, fill:str="black", stroke:str|None=None, rx:int|None=None, ry:int|None=None, pathLength:int|None=None, **additional) -> None:
    """
appends `rect` element to **parent** with given attributes

Parameters
----------
parent : Element or ElementTree
    parent of _this_ element
x, y : int
    top left point of **rect**
width, height : int
    distance from top left point
rx, ry : int or None, optional
    border radius of **rect**
pathLength : int or None, optional
    specify a total length for the path in user units
fill : string, deafult=black
    color of **rect**
stroke : string or None, optional
    border color of **rect**
**additional
    additional attributes

Returns
-------
None
    """
    rect_attrib = {"x": str(x), "y": str(y), "width": str(width), "height": str(height), "fill": str(fill)}
    if stroke is not None: rect_attrib["stroke"] = stroke
    if rx is not None: rect_attrib["rx"] = str(rx)
    if ry is not None: rect_attrib["ry"] = str(ry)
    if pathLength is not None: rect_attrib["pathLength"] = str(pathLength)
    for key, value in additional.items(): rect_attrib[key] = str(value) if type(value) in (int, float, bool) else convert_iter(value)
    rect = ET.SubElement(parent.getroot() if type(parent) == Document else parent , "rect", **rect_attrib)

def draw_line(parent:ET.Element|Document, x1:int, y1:int, x2:int, y2:int, stroke:str="black", pathLength:int|None=None, **additional) -> None:
    """
appends `line` element to **parent** with given attributes

Parameters
----------
parent : Element or ElementTree
    parent of _this_ element
x1, y1 : int
    point of the line start
x2, y2 : int
    point of the line end
width, height : int
    distance from top left point
stroke : string, default=black
    color of the **line**
pathLength : int or None, optional
    specify a total length for the path in user units
**additional
    additional attributes

Returns
-------
None
    """
    line_attrib = {"x1": str(x1), "y1": str(y1), "x2": str(x2), "y2": str(y2), "stroke": str(stroke)}
    if pathLength is not None: line_attrib["pathLength"] = str(pathLength)
    for key, value in additional.items(): line_attrib[key] = str(value) if type(value) in (int, float, bool) else convert_iter(value)
    line = ET.SubElement(parent.getroot() if type(parent) == Document else parent , "line", **line_attrib)

if __name__ == "__main__":
    doc = Document(gen_root(1000, 1000, (0, 0, 100, 100)))
    draw_rect(doc, 25, 25, 50, 50, "red")
    draw_line(doc, 25, 25, 75, 75, "green")
    doc.dump()
    doc.write("test.svg", "utf-8")
