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
    bl_idname = "jitter.add"
    bl_label = "Adds displacement jitter to object"

    def execute(self, context):
        obj = bpy.context.active_object

        if obj and obj.type == "MESH":
            # Displacement modifier
            bpy.ops.object.modifier_add(type="DISPLACE")

            # Displacement settings
            bpy.context.object.modifiers["Displace"].texture_coords = 'GLOBAL'
            bpy.ops.object.modifier_set_active(modifier="Displace")
            bpy.context.object.modifiers["Displace"].direction = 'RGB_TO_XYZ'
            bpy.context.object.modifiers["Displace"].space = 'GLOBAL'
            bpy.context.object.modifiers["Displace"].strength = 0.015 # Maybe strength should be a slider before it is applied?

            # Displacement texture
            # It adds the displacement modifier and settings fine but is unable to apply this texture
            bpy.ops.texture.new()
            bpy.data.textures["Texture"].type = 'CLOUDS'
            bpy.data.textures["Texture"].noise_basis = 'CELL_NOISE'
            bpy.data.textures["Texture"].noise_scale = 0.5

            return {"FINISHED"}
        else:
            print("Jitter cannot be applied to selected item.")
            return {"CANCELLED"}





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
        row = self.layout.row(align=True)
        row.operator("jitter.add", text="Add jitter")

        self.layout.separator()  # seperator in the panel


# Register
def register():
    bpy.utils.register_class(JITTER_OT_add)
    bpy.utils.register_class(JITTER_PT_my_custom_panel)


# Unregister
def unregister():
    bpy.utils.unregister_class(JITTER_PT_my_custom_panel)
    bpy.utils.unregister_class(JITTER_OT_add)


register()

# if __name__ == "__main__":
#     register()
