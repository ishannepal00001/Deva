import socket
from typing import Annotated
from annotated_doc import Doc 
import uvicorn

class Deva:
    def __init__(self, 
                 title: Annotated[str, Doc(
                 """
                 Name of the application
                 """
                 )],
                 description: Annotated[str, Doc(
                 """
                 Description for the application
                 """
                 )] ) -> None:
        self.title = title
        self.description = description

    def _layer_deva(self):
        ...

    def run(self, host):
        """
        Handles the api layer communicating with the app
        Depends on: _get_app() - for handling the socket configuration
        """
        callable = self._layer_deva();
        
        return 

class App:
    ...
