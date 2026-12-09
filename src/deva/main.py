class Deva:
    def __init__(self) -> None:
        pass

    def _get_app(self) -> App:
        """
        Handles the socket config accordingly the parameters are passed! 
        """
        app = App()
        return app

    def run(self, host):
        """
        Handles the api layer communicating with the app
        Depends on: _get_app() - for handling the socket configuration
        """
        app: App = self._get_app()
        return app

class App:
    ...
