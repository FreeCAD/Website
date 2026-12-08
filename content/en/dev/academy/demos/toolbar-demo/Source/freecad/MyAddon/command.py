# SPDX-License-Identifier: CC0-1.0
# SPDX-FileNotice: Part of the Addon Academy "Extend Toolbar" demo.


class Command:

    def GetResources ( self ):
        return {
            'MenuText' : 'Command' ,
            'ToolTip' : 'Logs a debug message.' ,
            'Pixmap' : ''
        }

    def Activated ( self ):
        print('Command::Activated')
