import bpy


def main(preset_name: str = "Cyberpunk_Gameplay_Perf", export_mode: str = 'GAME'):
    if 'unity_city_kit' not in bpy.context.preferences.addons:
        bpy.ops.preferences.addon_enable(module='unity_city_kit')

    # Load preset
    op = bpy.ops.uck.load_preset
    op(name=preset_name)

    # Generate demo scene using operator
    bpy.ops.uck.generate_demo_scene()

    # Validate
    bpy.ops.uck.validate_city()

    # Export
    if export_mode == 'GAME':
        bpy.ops.uck.export_city('INVOKE_DEFAULT', mode='GAME')
    else:
        bpy.ops.uck.export_city('INVOKE_DEFAULT', mode='FILM')


if __name__ == "__main__":
    main()


