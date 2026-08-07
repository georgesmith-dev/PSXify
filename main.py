# PSXify - This is my first blender add-on script, so I will be
# doing a lot of commenting to help process and understand my code

bl_info = {
    "name": "PSXify",
    "description": "Apply Playstation inspired displacement modifier",
    "author": "George Wilding",
    "version": (0, 8),
    "blender": (5, 2, 0),
    "location": "3D Viewport > Sidebar > Panel",
    "doc_url": "https://github.com/georgesmith-dev/PSXify/blob/main/main.py",
}

# Libraries
import bpy
from bpy.types import Operator


# Classes:
class JITTER_OT_add(Operator):
    # Adds jitter displacement modifier
    bl_idname = "jitter.add"
    bl_label = "Adds displacement"
    bl_options = {"REGISTER", "UNDO"}  # Enables user to Ctrl+Z displacement

    def execute(self, context):
        obj = bpy.context.active_object

        if obj and obj.type == "MESH":
            # Displacement modifier
            bpy.ops.object.modifier_add(type="DISPLACE")
            displace_mod = obj.modifiers[
                "Displace"
            ]  # Get thew new displace modifier from the obj modifier list

            # bpy.ops -> action | obj.modifiers[] -> gives you obj to edit

            # Noise texture
            tex = bpy.data.textures.new(name="Noise", type="CLOUDS")
            displace_mod.texture = tex  # Assign texture to displace modifier

            # Custom displacement settings
            displace_mod.texture_coords = "GLOBAL"
            displace_mod.direction = "RGB_TO_XYZ"
            displace_mod.space = "GLOBAL"
            displace_mod.strength = 0.015

            # Custom noise settings
            tex.noise_basis = "CELL_NOISE"
            tex.noise_scale = 0.5

            return {"FINISHED"}
        else:
            print("Jitter cannot be applied to selected item.")
            return {"CANCELLED"}


# Panel
class JITTER_PT_my_custom_panel(bpy.types.Panel):

    # where to add the panel in the ui
    bl_idname = "JITTER_PT_my_custom_panel"  # str id used to register and call class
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


# register()

if __name__ == "__main__":
    register()
