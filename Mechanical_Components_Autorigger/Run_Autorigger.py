# this code can be copied directly into Maya
import maya.cmds as cmds
import sys
# ()()()() INSERT YOUR WORKING MAYA SCRIPTS DIRECTORY HERE ()()()()
sys.path.append( '/inner_workings' )

# CONTROLLER
"""
# edit functions
import ../inner_workings/editor
def randomizeChildControls(*args):
    editor.randomizeChildControls()

def randomizeRotationChildControls(*args):
    editor.randomizeRotationChildControls()

def resetControlPositions(*args):
    editor.resetControlPositions()

def resetControlRotations(*args):
    editor.resetControlRotations()

def proportionalTranslateControls(*args):
    editor.proportionalControls()

# creator functions
import creator
def createMasterControls(*args):
    creator.createMasterControls()

def create_subAssemblies(*args):
    creator.create_subAssemblies()

def cancel_subAssemblies(*args):
    creator.cancel_subAssemblies()
"""
# VIEW with UI here

windowWidth = 512

cmds.window("Mechanical Components Autorigger", width=windowWidth, sizeable=True, minimizeButton=True, maximizeButton=True)

# Main layout
main_layout = cmds.columnLayout(adjustableColumn=True, rowSpacing=8, columnOffset=("both", 10))

# Two-tab interface
tabs = cmds.tabLayout(innerMarginWidth=10,innerMarginHeight=10)

# ==================================
# TAB 1 - MECHANICAL COMPONENTS LIBRARY
# ==================================

tab_library = cmds.columnLayout(adjustableColumn=True, rowSpacing=8)

cmds.text(label="COMPONENT LIBRARY", font="boldLabelFont", height=30)

cmds.columnLayout(
    adjustableColumn=False,
    rowSpacing=8
)

cmds.text(
    label="test",
    font="boldLabelFont",
    height=30,
    align="left"
)

for i in range(5):
    cmds.button(label="Item " + str(i + 1), height=25)

cmds.text(
    label="see how it goes",
    font="boldLabelFont",
    height=30,
    align="left"
)

#cmds.picture
cmds.setParent("..")
cmds.setParent("..")

# ==================================
# TAB 2 - COMPONENT EDITING TOOLS
# ==================================

tab_editor = cmds.columnLayout(
    adjustableColumn=True,
    rowSpacing=8
)


cmds.text(
    label="EDITING TOOLS",
    font="boldLabelFont",
    height=30,
    align="center"
)

#make this label appear if nothing is selected
cmds.text(
    label="Select mechanical components to edit them",
    font="boldLabelFont",
    height=20,
    align="center"
)

# Vertex utilities
cmds.frameLayout(
    label="Vertex Utilities",
    collapsable=True,
    collapse=False,
    marginWidth=10,
    marginHeight=10
)

cmds.columnLayout(
    adjustableColumn=True,
    rowSpacing=6
)

cmds.button(
    label="Select Connected Vertices",
    height=32,
    command=lambda *_: self.select_connected_vertices()
)

cmds.button(
    label="Select Border Vertices",
    height=32
)

cmds.button(
    label="Select Hard Edges",
    height=32
)

cmds.setParent("..")
cmds.setParent("..")

# Mesh utilities
cmds.frameLayout(
    label="Mesh Utilities",
    collapsable=True,
    collapse=False,
    marginWidth=10,
    marginHeight=10
)

cmds.columnLayout(
    adjustableColumn=True,
    rowSpacing=6
)

cmds.button(
    label="Freeze Transforms",
    height=32,
    command=lambda *_: self.freeze_transforms()
)

cmds.button(
    label="Delete History",
    height=32,
    command=lambda *_: self.delete_history()
)

cmds.setParent("..")
cmds.setParent("..")

cmds.setParent("..")

# Assign tab labels
cmds.tabLayout(
    tabs,
    edit=True,
    tabLabel=[
        (tab_library, "create components"),
        (tab_editor, "editing tools")
    ]
)

"""          
tabs = cmds.tabLayout(innerMarginWidth=8, innerMarginHeight=8)
#UNBIND COMMANDS FIRST
tab_1 = cmds.columnLayout(  rowSpacing=8, rowSpacing=8 )
tab_2 - cmds.columnLayout( adjustableColumn=True, rowSpacing=8 )
cmds.text( label='', align="left" )
cmds.text( label='Create Control Name Prefix', align="left" )
cmds.textField('controlNamePrefix', editable=True, text='', width=windowWidth)
cmds.text( label='', align="left" )
# backgroundColor=[0,0.3,0.5],
#cmds.button(width=windowWidth, label="Create Exploded View Controls", align="left", command=createMasterControls)
cmds.button(width=windowWidth, label="Launch Autorig Editor", align="left")
cmds.text( label='', align="left" )
cmds.setParent( '..' )

child2 = cmds.rowColumnLayout( numberOfColumns=2 )
cmds.text( label='', align="left" )
cmds.text( label='Child Controls', align="left" )
cmds.text( label='', align="left" )
cmds.text( label='Randomize positions', align="left" )
cmds.floatSliderGrp('positionRandomizer_UIctrl', field=True, minValue=-0.0, maxValue=10.0, fieldMinValue=0.0, fieldMaxValue=10.0, value=0, changeCommand=randomizeChildControls, width=windowWidth )
cmds.text( label='Translate child controls proportionally', align="left" )
cmds.floatSliderGrp('proportionalTranslate_UIctrl', field=True, minValue=-0.0, maxValue=10.0, fieldMinValue=0.0, fieldMaxValue=10.0, value=0, changeCommand=proportionalTranslateControls, width=windowWidth )
cmds.separator()
#cmds.text( label='Randomize axes', align="left" )
cmds.text( label='', align="left" )
cmds.text( label='Randomize control rotations', align="left" )
cmds.floatSliderGrp('rotationRandomizer_UIctrl', field=True, minValue=-0.0, maxValue=360.0, fieldMinValue=0.0, fieldMaxValue=360.0, value=0, changeCommand=randomizeRotationChildControls, width=windowWidth )
cmds.text( label='', align="left" )
cmds.separator()
cmds.button(width=windowWidth, label="Reset Positions", align="left", command=resetControlPositions)
cmds.button(width=windowWidth, label="Reset Rotations", align="right", command=resetControlRotations)
cmds.text( label='', align="left" )
cmds.setParent( '..' )

cmds.tabLayout( tabs, edit=True, tabLabel=((child1, 'Create New Controls'), (child2, 'Edit Controls')), width=windowWidth )
"""
cmds.showWindow()

