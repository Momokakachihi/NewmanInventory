import os
import tempfile
import unittest
from unittest.mock import patch

import desktop_app


class DesktopAppTests(unittest.TestCase):
    def test_closing_window_stops_server(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch.dict(os.environ, {"LOCALAPPDATA": directory}):
                with patch.object(desktop_app.tk, "Tk") as tk_window, \
                     patch.object(desktop_app.tk, "Label"), \
                     patch.object(desktop_app.tk, "Button"), \
                     patch.object(desktop_app, "get_connection"), \
                     patch.object(desktop_app, "make_server") as make_server, \
                     patch.object(desktop_app.threading, "Thread"):
                    window = tk_window.return_value
                    server = make_server.return_value
                    desktop_app.main()
                    window.protocol.assert_called_once()
                    event, close_callback = window.protocol.call_args.args
                    self.assertEqual(event, "WM_DELETE_WINDOW")
                    close_callback()
                    server.shutdown.assert_called_once_with()
                    server.server_close.assert_called_once_with()
                    window.destroy.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
