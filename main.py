# PSXify - This is my first blender add-on script, so I will be
# doing a lot of commenting to help process and understand my code

bl_info = {
    "name": "PSXify",
    "description": "Apply displacement modifier",
    "author": "George Wilding",
    "version": (0, 0, 1),
    "blender": (5, 2, 0),
    "location": "3D Viewport > Sidebar > Panel",
    "doc_url": "INSERT GITHUB LINK",
    "category": "Modifier",
}

# Libraries
import os
import bpy
from bpy.props import BoolProperty, FloatProperty, IntProperty
from bpy.types import Operator, Panel, PropertyGroup


# Classes:
class JITTER_OT_add(Operator):
    # Adds jitter displacement modifier
    pass


def apply_jitter_modifiers():
    pass  # Perhaps we may need this seperate?


# Panel
class JITTER_PT_my_custom_panel(bpy.types.Panel):

    # where to add the panel in the ui
    bl_space_type = "VIEW_3D"  # 3d viewport area
    bl_region_type = "UI"  # Sidebar region

    # add labels
    bl_category = "PSXify"  # name found in the sidebar
    bl_label = "Add displacement"  # name found at the top of the panel

    def draw(self, context):
        """define the layout of the panel"""
        row = self.layout.row()
        row.operator(
            "mesh.primitive_cube_add", text="Add cube"
        )  # added cube as placeholder

        self.layout.separator()  # seperator in the panel


# Register
def register():
    bpy.utils.register_class(JITTER_PT_my_custom_panel)


# Unregister
def unregister():
    bpy.utils.unregister_class(JITTER_PT_my_custom_panel)


register()

# if __name__ == "__main__":
#     register()
