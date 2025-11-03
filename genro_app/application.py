# Copyright (c) 2025 Softwell Srl, Milano, Italy
# SPDX-License-Identifier: Apache-2.0
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""GenroApplication - Base class for Genro applications."""


class GenroApplication:
    """
    Base class for Genro applications.

    Provides a minimal foundation for building applications without imposing
    dependencies on databases, APIs, or other infrastructure. Applications
    can extend this class and add the features they need.

    Usage:
        class MyApp(GenroApplication):
            def __init__(self):
                super().__init__()
                # Your initialization here

            def on_start(self):
                # Called when app starts
                pass

            def on_close(self):
                # Called when app closes
                pass

        # Use as context manager
        with MyApp() as app:
            # Your app logic
            pass

        # Or manually
        app = MyApp()
        app.start()
        try:
            # Your app logic
            pass
        finally:
            app.close()
    """

    def __init__(self):
        """Initialize the application."""
        self._started = False
        self._closed = False

    def start(self) -> None:
        """
        Start the application.

        Calls on_start() hook if not already started.
        """
        if self._started:
            return

        self.on_start()
        self._started = True

    def close(self) -> None:
        """
        Close the application and cleanup resources.

        Calls on_close() hook if not already closed.
        """
        if self._closed:
            return

        self.on_close()
        self._closed = True

    def on_start(self) -> None:
        """
        Hook called when application starts.

        Override this method to add custom startup logic.
        """
        pass

    def on_close(self) -> None:
        """
        Hook called when application closes.

        Override this method to add custom cleanup logic.
        """
        pass

    def __enter__(self):
        """Context manager entry - starts the application."""
        self.start()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit - closes the application."""
        self.close()
        return False  # Don't suppress exceptions
