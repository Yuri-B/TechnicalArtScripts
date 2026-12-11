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


WINDOW = "mechanicalAutorigCreator"
GRID = "assetBrowserGrid"
CATEGORY_LIST = "assetBrowserCategories"

UI = {}

#########
# Features to be autorigged are here. Maybe separete them into a separate file

ASSETS = [
    {"name": "Rock Generator", "category": "Geometry",
     "description": "Procedural rock generator."},

    {"name": "Tree Generator", "category": "Geometry",
     "description": "Procedural tree generator."},

    {"name": "Scatter Tool", "category": "Tools",
     "description": "Distributes objects across a surface."},

    {"name": "Mesh Cleaner", "category": "Tools",
     "description": "Mesh cleanup utility."},

    {"name": "Surface Shader", "category": "Materials",
     "description": "Basic surface shader setup."},

    {"name": "Wood Material", "category": "Materials",
     "description": "Procedural wood material."},

    {"name": "Character Rig", "category": "Rigs",
     "description": "Character rig template."},

    {"name": "Vehicle Rig", "category": "Rigs",
     "description": "Vehicle rig template."},
]


#########
# UPDATE INFORMATION PANEL

def select_asset(asset):

    UI["selected"] = asset

    cmds.text(
        UI["detail_name"],
        edit=True,
        label=asset["name"]
    )

    cmds.text(
        UI["detail_category"],
        edit=True,
        label="Category: " + asset["category"]
    )

    cmds.text(
        UI["detail_description"],
        edit=True,
        label=asset["description"]
    )


#########
# FILTER AND POPULATE ASSET GRID

def populate_grid(*args):

    category = cmds.textScrollList(
        CATEGORY_LIST,
        query=True,
        selectItem=True
    )

    category = category[0] if category else "All"

    # Remove existing asset cards
    children = cmds.gridLayout(
        GRID,
        query=True,
        childArray=True
    ) or []

    for child in children:
        cmds.deleteUI(child)

    # Filter assets
    filtered = []

    for asset in ASSETS:

        category_match = (
            category == "All"
            or asset["category"] == category
        )

        #if category_match and search_match:
        if category_match:
            filtered.append(asset)

    # Populate grid
    cmds.setParent(GRID)

    for asset in filtered:

        cmds.iconTextButton(
            style="textOnly",
            label=asset["name"],
            width=145,
            height=85,
            command=lambda *args, a=asset: select_asset(a)
        )


#########
# MAIN WINDOW
windowWidth = 900

def create_mode_all_panels_on_left(tab_library):
    
    # MAIN THREE-PANEL AREA
    browser_layout = cmds.rowLayout(
        numberOfColumns=2,
        adjustableColumn=2,
        columnWidth3=(175, 540, 220),
        columnAttach=[
            (1, "both", 5),
            (2, "both", 5),
            (3, "both", 5)
        ]
    )

    create_mode_left_panels(browser_layout)
    create_mode_center_panels(browser_layout)

    

    

    cmds.setParent(tab_library)
 
    

def create_mode_left_panels(browser_layout):
    #########
    # LEFT PANEL: CATEGORIES

    cmds.frameLayout(
        label="Categories",
        collapsable=False
    )

    cmds.textScrollList(
        CATEGORY_LIST,
        allowMultiSelection=False,
        append=[
            "All",
            "Geometry",
            "Materials",
            "Tools",
            "Rigs"
        ],
        selectItem="All",
        selectCommand=populate_grid
    )

    cmds.setParent(browser_layout)


def create_mode_center_panels(browser_layout):

    #########
    # CENTER PANEL: ASSET GRID
    assets_frame = cmds.frameLayout(
        label="Assets",
        collapsable=False
    )

    cmds.scrollLayout(
        childResizable=True
    )

    cmds.gridLayout(
        GRID,
        numberOfColumns=3,
        cellWidthHeight=(155, 95),
        autoGrow=True
    )

    cmds.setParent(browser_layout)


def edit_mode_content(tab_editor):
    """
    cmds.text(
        label="Select mechanical components to edit them",
        font="boldLabelFont",
        height=20,
        align="center"
    )
    """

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
    )

    cmds.button(
        label="Select Border Vertices",
        height=32
    )

    cmds.button(
        label="Select Hard Edges",
        height=32
    )

    cmds.setParent(tab_editor)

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
    )

    cmds.button(
        label="Delete History",
        height=32,
    )

    cmds.setParent(tab_editor)


def initialize_window():
    ######THIS IS THE MAIN FUNCTION
    if cmds.window(WINDOW, exists=True):
        cmds.deleteUI(WINDOW)

    cmds.window(
        WINDOW,
        title="Mechanical Components Autorigger",
        widthHeight=(windowWidth, 600),
        sizeable=True,
        minimizeButton=True, 
        maximizeButton=True
    )

    # Two-tab interface
    tabs = cmds.tabLayout(
        innerMarginWidth=10, 
        innerMarginHeight=10
    )

    cmds.setParent(tabs)

    ##########
    ##########
    # TAB 1 - MECHANICAL COMPONENTS LIBRARY
    ###

    tab_library = cmds.columnLayout(
        adjustableColumn=True, 
        rowSpacing=8
    )

    cmds.text(
        label="COMPONENT LIBRARY", 
        font="boldLabelFont", 
        height=30
    )

    create_mode_all_panels_on_left(tab_library)

    cmds.setParent("..")

    
    #have the create mode on the left panel

    #########
    #########
    # TAB 2 - COMPONENT EDITING TOOLS
    ###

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

    edit_mode_content(tab_editor)

    cmds.setParent("..")

    #populate with edit mode content
    

    #EDIT TAB NAMES
    # Assign tab labels

    cmds.tabLayout(
        tabs,
        edit=True,
        tabLabel=[
            (tab_library, "create components"),
            (tab_editor, "editing tools")
        ]
    )
    
    cmds.showWindow()

    
initialize_window()

"""
UI["selected"] = None
populate_grid()
"""





