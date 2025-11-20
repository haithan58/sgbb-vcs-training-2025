import maya.cmds as cmds


def create_simple_window():
    # Delete the window if it already exists
    if cmds.window("git_Training_Window", exists=True):
        cmds.deleteUI("git_Training_Window")

    # Create the window
    window = cmds.window("git_Training_Window",
                         title="Git Training Window", widthHeight=(200, 100))

    # Create a layout and add a button
    cmds.columnLayout(adjustableColumn=True)
    cmds.button(label="Click Me",
                command=lambda *args: print("Button clicked!"))
    cmds.showWindow(window)


# Call the function to create the window
create_simple_window()
