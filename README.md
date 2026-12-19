# Common

A shared Python 3 support library used across many of Shaun Jackson's projects. It provides reusable modules for XML-based configuration management, wxPython GUI controls and dialogs, window state persistence, image rendering and drawing, progress/ETA tracking, caching, debugging, web scraping, RAR archive handling, YouTube Music data models, and XISF astronomical image I/O.

## Compatibility

- **Python 3**

## Installation

1. Clone or copy this repository to a folder on your machine (for example, `E:\Documents\Development\PythonDev\Common` or `/path/to/Common`).

2. Add that folder to your `PYTHONPATH` environment variable so your projects can import these modules directly:

   - **Windows (System Environment Variables):**
     Open *Edit the system environment variables* → *Environment Variables...*, then create or edit `PYTHONPATH` and add the full path to this folder (e.g., `E:\Documents\Development\PythonDev\Common`).
   - **Windows (PowerShell, current session):**
     ```powershell
     $env:PYTHONPATH = "E:\Documents\Development\PythonDev\Common;$env:PYTHONPATH"
     ```
   - **Windows (Command Prompt, current session):**
     ```cmd
     set PYTHONPATH=E:\Documents\Development\PythonDev\Common;%PYTHONPATH%
     ```
   - **macOS / Linux (`bash` / `zsh`):**
     ```bash
     export PYTHONPATH="/path/to/Common:$PYTHONPATH"
     ```

3. Install the primary GUI dependency (`wxPython`):

   ```bash
   pip install wxpython
   ```

### Optional Module Dependencies

Some standalone modules require additional packages or external tools if you use them:

| Module(s) | Dependency | Install / Requirement |
| --- | --- | --- |
| `ImagePanel.py`, `Website.py` | `requests` | `pip install requests` |
| `Website.py` | `beautifulsoup4` | `pip install beautifulsoup4` |
| `xisf.py` | `numpy`, `lz4` | `pip install numpy lz4` |
| `RarProcessor.py` | `unrar.exe` | `unrar.exe` must be available on your system `PATH` |

---

## Documentation

The library modules are documented below in alphabetical order by filename.

### `ConfigBook.py`

Tabbed `wx.Notebook` container that organizes configuration controls into named sections (`ConfigPanel` tabs).

- **`ConfigBook(wx.Notebook)`**
  - `__init__(parent)`: Initializes the notebook and internal section-to-panel map.
  - `AddConfigItem(section, label, configItem, options=None)`: Finds or creates a `ConfigPanel` tab for `section`, adds a bound widget for `configItem` with the given `label`, and returns the created control.
  - `AddCustomConfigPanel(section, label, panel, options=None)`: Reparents a custom `wx.Panel` into the notebook as a tab named `section`. Returns `False` if the section already exists, or `True` on success.

---

### `ConfigBookDialog.py`

Resizable modal `wx.Dialog` wrapping a `ConfigBook` with an **OK** button.

- **`ConfigBookDialog(wx.Dialog)`**
  - `__init__(parent, title='Configuration')`: Creates the dialog containing a `ConfigBook` and standard `wx.OK` button.
  - `GetConfigBook()`: Returns the underlying `ConfigBook` instance.
  - `AddConfigItem(section, label, configItem, options=None)`: Adds a configuration item to the specified section tab and recalculates the dialog layout/size.
  - `AddCustomConfigPanel(section, label, panel, options=None)`: Adds a custom panel tab to the dialog and refits the layout if added successfully.
  - `ShowModal()`: Invalidates cached sizes, lays out the active page and dialog, fits the window, and shows the modal dialog.

---

### `ConfigFile.py`

XML-backed hierarchical configuration file reader and writer accessed via slash-delimited paths (e.g., `/Section/Key`).

- **`ConfigFile`**
  - `__init__(filename=None, path=None, newExtension='xml', autoCommit=True, rootNodeName='root')`: Resolves the config file path (defaulting to the running script's folder and name with `.xml`), loads existing XML, or creates a new file if none exists.
  - `Save()`: Pretty-indents the XML tree and writes it to disk.
  - `Load()`: Parses the XML configuration file, creating a fresh root element (and saving if `autoCommit` is enabled) if the file does not exist.
  - `FindElement(path, readOnly=False)`: Navigates a `/`-delimited path in the XML tree, creating missing intermediate nodes unless `readOnly=True`.
  - `WriteStringValue(path, value)`: Writes `str(value)` to `path` and saves if `autoCommit` is enabled.
  - `ReadStringValue(path, default=None, readOnly=False)`: Reads a string from `path`, returning (and saving, unless `readOnly=True`) `default` if unset.
  - `ReadIntegerValue(path, default=None, readOnly=False)`: Reads and converts a value to `int`.
  - `ReadFloatValue(path, default=None, readOnly=False)`: Reads and converts a value to `float`.
  - `ReadBooleanValue(path, default=None, readOnly=False)`: Reads and parses a boolean (`'true'`/`'false'` case-insensitively, falling back to `bool`).
  - `WriteIntegerValue(path, value)`: Writes an integer value as a string to `path`.
  - `WriteArray(path, key, values)`: Replaces all children under `path` with `<key>` entries (supports scalar items or dictionaries serialized as child tags).
  - `UpdateArray(path, key, values)`: Appends any items from `values` not already stored in the array at `path`.
  - `ReadArray(path)`: Reads child elements under `path` as a list of strings or dictionaries.
  - `ReadArrayWithTags(path)`: Reads direct leaf child elements under `path` as a `{tag: text}` dictionary.
  - `GetRootKeys()`: Returns a list of top-level child tag names under the XML root.
  - `GetParentNode(path)`: Returns the parent XML element for `path` (read-only).
  - `DeletePath(path)`: Removes the element at `path` from its parent and saves if `autoCommit` is enabled.
  - `DeleteKey(path, key)`: Removes the first child named `key` under `path` and saves if `autoCommit` is enabled.
  - `IsValidXMLCharacter(ch)`: Checks whether a character is ASCII alphanumeric or `_`.
  - `SafeTag(name)`: Encodes characters that are invalid in XML tag names into uppercase hex and prefixes `_` if the tag begins with a digit.

---

### `ConfigItem.py`

Typed descriptor binding a single `ConfigFile` path, default value, and data type so UI controls and application code can read/write settings consistently.

- **Type Constants**: `TYPE_STRING` (`0`), `TYPE_INTEGER` (`1`), `TYPE_BOOLEAN` (`2`), `TYPE_FILE` (`3`), `TYPE_DIRECTORY` (`4`), `TYPE_FLOAT` (`5`).
- **`ConfigItem`**
  - `__init__(configFile, path, name, defaultValue=None, variableType=TYPE_STRING)`: Creates a typed binding to `path` inside `configFile`.
  - `GetVariableType()`: Returns the item's `TYPE_*` constant.
  - `GetName()` / `GetPath()`: Returns the item's logical name or XML path.
  - `Read()` / `Write(value)`: Reads or writes the value using the item's configured type.
  - `ReadStringValue()` / `WriteStringValue(value)`: Reads or writes the underlying string value.
  - `ReadIntegerValue()` / `WriteIntegerValue(value)`: Reads or writes the underlying integer value.
  - `ReadFloatValue()`: Reads the underlying float value.
  - `ReadBooleanValue()` / `WriteBooleanValue(value)`: Reads or writes the underlying boolean value (accepting `bool`, `'true'`, `'yes'`, `'1'`).
  - `IsStringType()` / `IsString()` / `IsInteger()` / `IsFloat()` / `IsBoolean()` / `IsFile()` / `IsDirectory()`: Type predicate helpers (`IsStringType()` is `True` for string, file, and directory items).

---

### `ConfigPanel.py`

`wx.Panel` that arranges configuration items in a two-column labeled grid (`LabelledCtrlGrid`) and selects the appropriate config-bound control automatically.

- **`ConfigPanel(wx.Panel)`**
  - `__init__(parent)`: Initializes the panel and builds the labeled control grid.
  - `CreateScreen()`: Creates the internal `LabelledCtrlGrid` inside a vertical sizer.
  - `AddConfigItem(label, configItem, options=None)`: Creates a `ConfigTextCtrl` (string/integer/float), `ConfigCheckBox` (boolean), `ConfigFilePickerCtrl` (file; supports `'message'` and `'wildcard'` in `options`), or `ConfigDirPickerCtrl` (directory; supports `'message'` in `options`), adds it to the grid, updates layout, and returns the control.

---

### `Debug.py`

Preferred call-stack-aware debug logging module. Automatically indents output according to call-stack depth, supports filtering by debug level, module, class, function, and method, and can load settings from a `ConfigFile`.

- **Level Constants**: `DEBUG_LEVEL_MIN` (`0`), `DEBUG_LEVEL_MED` (`5`), `DEBUG_LEVEL_MAX` (`9`).
- **Setup & Configuration**:
  - `ExeFolderNewFilename(newFilename)`: Builds a file path in the running script's directory.
  - `DEBUG_FILENAME(filename)`: Sets the output log file path (default: `debug.txt` in the executable folder).
  - `DEBUG_CONFIG(config)` / `DEBUG_LOAD_CONFIG()`: Attaches a `ConfigFile` and loads `/Debug/*` settings (enabled state, level, filename/line-number display, console mirroring, indent factor, and allow/disallow lists).
  - `DEBUG_ON()` / `DEBUG_OFF()`: Controls whether debug output is active.
  - `DEBUG_SET_LEVEL(level)`, `DEBUG_SET_LEVEL_MIN()`, `DEBUG_SET_LEVEL_MED()`, `DEBUG_SET_LEVEL_MAX()`: Sets the active verbosity threshold.
  - `DEBUG_INDENT_FACTOR(value)`: Sets the number of spaces per call-stack indentation level.
  - `DEBUG_SHOW_FILENAME()` / `DEBUG_HIDE_FILENAME()`: Toggles source filename prefixes in log lines.
  - `DEBUG_SHOW_LINENUMBER()` / `DEBUG_HIDE_LINENUMBER()`: Toggles line number prefixes in log lines.
  - `DEBUG_ALLOW_LINE_NUMBER_WITHOUT_PREFIX()` / `DEBUG_DISALLOW_LINE_NUMBER_WITHOUT_PREFIX()`: Controls whether line numbers appear when full prefixes are off.
- **Filtering**:
  - `DEBUG_ALL_MODULES()`, `DEBUG_ALLOWED_MODULE(moduleName)`, `DEBUG_DISALLOWED_MODULE(moduleName)`: Manages module-level filters.
  - `DEBUG_ALL_CLASSES()`, `DEBUG_ALLOWED_CLASS(className)`, `DEBUG_DISALLOWED_CLASS(className)`: Manages class-level filters.
  - `DEBUG_ALL_FUNCTIONS()`, `DEBUG_ALLOWED_FUNCTION(functionName)`, `DEBUG_DISALLOWED_FUNCTION(functionName)`: Manages standalone function filters.
  - `DEBUG_ALL_METHODS()`, `DEBUG_ALLOWED_METHOD(className, methodName)`, `DEBUG_DISALLOWED_METHOD(className, methodName)`: Manages per-class method filters.
- **Logging**:
  - `DEBUG(message, printPrefix=False, level=DEBUG_LEVEL_MAX)`: Writes a formatted, stack-indented log message (and optionally mirrors to console).
  - `DEBUG_MIN(message, printPrefix=False)`, `DEBUG_MED(message, printPrefix=False)`, `DEBUG_MAX(message, printPrefix=False)`: Level-specific shortcuts for `DEBUG()`.
  - `DEBUG_VARIABLE(key, value, level=DEBUG_LEVEL_MAX)`, `DEBUG_VARIABLE_MIN(key, value)`, `DEBUG_VARIABLE_MED(key, value)`, `DEBUG_VARIABLE_MAX(key, value)`: Logs `key=[value]` at the given level.
  - `DEBUG_ENTRY(level=DEBUG_LEVEL_MIN)`, `DEBUG_ENTRY_MED()`, `DEBUG_ENTRY_MAX()`, `DEBUG_ENTRY_MESSAGE(message, level=DEBUG_LEVEL_MIN)`, `DEBUG_ENTRY_MESSAGE_MED(message)`, `DEBUG_ENTRY_MESSAGE_MAX(message)`: Logs function/method entry (optionally with a message).
  - `DEBUG_LEAVE(level=DEBUG_LEVEL_MIN)`, `DEBUG_LEAVE_MED()`, `DEBUG_LEAVE_MAX()`, `DEBUG_LEAVE_MESSAGE(message, level=DEBUG_LEVEL_MIN)`, `DEBUG_LEAVE_MESSAGE_MED(message)`, `DEBUG_LEAVE_MESSAGE_MAX(message)`: Logs function/method exit (optionally with a message).
- **Internal Helpers**: `AllowLineNumberWithoutPrefix()`, `IsDebugAllowed()`, `IsDebugLevelAllowed(level)`, `IsDebugClassAllowed(className)`, `IsDebugFunctionAllowed(functionName)`, `IsDebugMethodAllowed(className, method)`, `IsDebugModuleAllowed(moduleName)`, `IsDebugFunction(filename, functionName)`, `GetLastStackFrame(stack)`.

---

### `Debugger.py`

Legacy call-trace debug logger (used internally by `ConfigFile.py` and `Website.py`) that writes tab-indented call context trees to `debug.txt`.

- **Level Constants**: `DEBUG_LEVEL_ZERO` (`0`), `DEBUG_LEVEL_MIN` (`1`), `DEBUG_LEVEL_FUNCTION_BOUNDARY` (`1`), `DEBUG_LEVEL_FUNCTION_CONTENTS_MIN` (`2`), `DEBUG_LEVEL_FUNCTION_CONTENTS_MEDIUM` (`3`), `DEBUG_LEVEL_FUNCTION_CONTENTS_MAX` (`4`), `DEBUG_LEVEL_MAX` (`4`).
- **Control & Filtering**:
  - `DebugOn()`, `DebugOff()`, `DebugOffCompletely()`: Enables or disables trace output.
  - `DebugOnClass(className)` / `DebugOffClass(className)`: Enables or disables logging for a specific class name.
  - `SetDebugLevel(value)`, `SetDebugLevelZero()`, `SetDebugLevelMin()`, `SetDebugLevelFunction()`, `SetDebugLevelContentsMin()`, `SetDebugLevelContentsMedium()`, `SetDebugLevelContentsMax()`, `SetDebugLevelMax()`: Sets the active numeric debug level.
- **Logging**:
  - `Debug(level, value)` / `DebugVariable(level, name, value)`: Logs a message or `name = [value]` with the current call-stack context.
  - `DebugFunctionEntry()`, `DebugFunctionEntryVariable(value)`, `DebugFunctionLeave()`, `DebugFunctionLeaveVariable(value)`: Logs function entry and exit boundaries.
  - `DebugFunctionContentsMin(value)`, `DebugFunctionContentsMinVariable(variable, value)`, `DebugFunctionContentsMedium(value)`, `DebugFunctionContentsMediumVariable(variable, value)`, `DebugFunctionContentsMax(value)`, `DebugFunctionContentsMaxVariable(variable, value)`: Logs detail messages and variables inside functions at min/medium/max verbosity.
- **Internal Helpers**: `IsDebugLevelAllowed(level)`, `IsClassDebugAllowed(className, notSetResult)`, `IsDebugAllowed(level, className)`, `GetClassNameFromFrame(frame)`, `GetFilenameFromFrame(frame)`, `GetLinenumberFromFrame(frame)`, `GetFunctionFromFrame(frame)`, `WriteTraceContext(fp, currentContext, newContext)`, `CopyTraceContext(traceContext)`.

---

### `DebugTest.py`

Standalone test script demonstrating `Debug.py` together with `ConfigFile.py` across classes, inheritance, and recursive functions.

- **`DisplayClass`**: Sample class with `Display()` demonstrating method logging.
- **`TestClass`** / **`TestOuterClass(TestClass)`**: Sample classes with `TestClassFunctionOuter(value)` and `TestClassFunctionInner(value)` demonstrating nested and inherited method call tracing.
- **`TestFunctionOuter(value)`** / **`TestFunctionInner(value)`**: Sample standalone recursive functions for testing stack indentation.
- **`main()`**: Configures `Debug.py` with `ConfigFile` and runs the test suite.

---

### `ExtendedDialogs.py`

Collection of custom wxPython controls, layout helpers, config-bound widgets (which automatically load from and save to `ConfigItem` / `ConfigFile`), progress bars with ETA calculation, and an interactive list/directory editor.

- **Progress Bar Format Placeholders**: `PROGRESSBAR_TIME_ELAPSED` (`$$ELAPSED$$`), `PROGRESSBAR_TIME_REMAIN` (`$$REMAIN$$`), `PROGRESSBAR_CONTEXT` (`$$CONTEXT$$`), `PROGRESSBAR_CONTEXT2` (`$$CONTEXT2$$`), `PROGRESSBAR_CONTEXT3` (`$$CONTEXT3$$`), `PROGRESSBAR_VALUE` (`$$VALUE$$`), `PROGRESSBAR_TOTAL` (`$$TOTAL$$`).
- **`ConfigTextCtrl(wx.TextCtrl)`**: Text input synced to a `ConfigItem` string value on text change (`OnEVT_TEXT`, `PropogateEvent`).
- **`ConfigFilePickerCtrl(wx.FilePickerCtrl)`**: File picker synced to a `ConfigItem` with drag-and-drop file support (`OnEVT_FILEPICKER_CHANGED`, `OnFileDropped`, `SetConfigValue`, `SetPath`, `PropogateEvent`).
- **`ConfigDirPickerCtrl(wx.DirPickerCtrl)`**: Directory picker synced to a `ConfigItem` with drag-and-drop support and runtime item rebinding (`OnEVT_DIRPICKER_CHANGED`, `OnFileDropped`, `SetConfigValue`, `SetPath`, `SetConfigItem`, `PropogateEvent`).
- **`ConfigChoice(wx.Choice)`**: Dropdown selector synced to a `ConfigItem` string value (`GetChoices`, `OnEVT_CHOICE`, `PropogateEvent`).
- **`ConfigSpinCtrl(wx.SpinCtrl)`**: Integer spinner synced to a `ConfigItem` integer value (`OnEVT_SPINCTRL`, `PropogateEvent`).
- **`ConfigCheckBox(wx.CheckBox)`**: Checkbox synced to a `ConfigItem` boolean value (`OnEVT_CHECKBOX`, `SetConfigValue`, `SetValue`, `SetConfigItem`, `PropogateEvent`).
- **`ConfigSplitterWindow(wx.SplitterWindow)`**: Splitter window that persists and restores its sash position in a `ConfigItem` (`OnSashChanged`, `SetSubWindowsVerticalSplit`, `SetSubWindowsHorizontalSplit`, `SetSubWindows`, `SetConfigItem`).
- **`LabelledCtrl(wx.Panel)`**: Pairs a single `wx.StaticText` label with a control horizontally or vertically (`SetCtrl(label, ctrl)`).
- **`LabelledCtrlGrid(wx.Panel)`**: Two-column `wx.FlexGridSizer` of labels and controls (`AddCtrl`, `SetLabel`, `HideRow`, `ShowRow`, `AddSpacer`, `GetRows`, `ClearRows`, `GetControlAtPosition`).
- **`ProgressBar(wx.Panel)`**: `PyGauge`-based progress bar with rolling-window ETA calculation (via `HistoryTracker`), custom format tokens, status messages, and a Cancel button (`Start`, `Finish`, `SetRange`, `SetValue`, `Draw`, `SetFormat`, `ConstructFormat`, `SetContext`, `SetContext2`, `SetContext3`, `SetStatus`, `SetFinishText`, `OnCancel`, `IsCancelled`, `ConvertMillisecondsToString`).
- **`ProgressBarGroup(wx.Panel)`**: Manages a vertical stack of `ProgressBar` instances addressed by `barNumber` or broadcast to all bars (`Start`, `Finish`, `SetRange`, `SetValue`, `SetFormat`, `ConstructFormat`, `SetContext`, `SetContext2`, `SetContext3`, `SetStatus`, `SetFinishText`, `IsCancelled`).
- **`ArrayFileDropTarget(wx.FileDropTarget)`**: Drag-and-drop target used by `ConfigArrayEditorPanel` to drop file/folder paths directly into a text entry (`OnDropFiles`).
- **`ConfigArrayEditorPanel(wx.Panel)`**: Scrollable list editor bound directly to an array in a `ConfigFile`, supporting adding, deleting, reordering, browsing for directories, and drag-and-drop (`InitUI`, `LoadData`, `SaveData`, `AddTextCtrl`, `SelectCtrl`, `OnNew`, `OnDelete`, `OnMoveUp`, `OnMoveDown`, `OnBrowse`, `UpdateButtons`, plus focus/click/text handlers).

---

### `ExtendedImage.py`

Subclass of `wx.Image` that adds direct pixel-level RGB drawing primitives.

- **`ExtendedImage(wx.Image)`**
  - `DrawLine(x, y, x2, y2, r, g, b)`: Draws a straight RGB line between `(x, y)` and `(x2, y2)`.
  - `DrawLineList(coordinates, r, g, b, closeLoop=False)`: Draws connected line segments through a sequence of `[x, y]` points, optionally closing the shape.
  - `DrawRectangle(x, y, width, height, r, g, b)` / `DrawSquare(x, y, length, r, g, b)`: Draws an outlined rectangle or square.
  - `DrawFilledRectangle(x, y, width, height, r, g, b)` / `DrawFilledSquare(x, y, length, r, g, b)`: Draws a filled rectangle or square.
  - `DrawArc(cx, cy, radius, startAngle, endAngle, r, g, b)`: Draws a circular arc between `startAngle` and `endAngle` (in degrees).
  - `DrawCircle(cx, cy, radius, r, g, b)` / `DrawFilledCircle(x, y, radius, r, g, b)`: Draws an outlined or filled circle.
  - `CalculateAngleInterval(radius)`: Calculates the angular step size (in degrees) for smooth arc/circle rasterization.

---

### `ExtendedProgressBar.py`

Standalone `wx.Panel` wrapping `PyGauge` with elapsed-time and rolling-window remaining-time (ETA) formatting via `HistoryTracker`.

- **Format Constants**: `FORMAT_TIME_ELAPSED` (`{:TIME_ELAPSED:}`), `FORMAT_TIME_REMAINING` (`{:TIME_REMAINING:}`).
- **`ExtendedProgressBar(wx.Panel)`**
  - `__init__(parent, id=wx.ID_ANY, maxRange=100, updateIncrement=0, historyDuration=10000)`: Creates the gauge panel with optional update throttling and ETA window duration.
  - `SetDrawValue(draw=True, drawPercent=True, font=None, colour=wx.BLACK, formatString='')`: Configures the gauge's display format string.
  - `SetBorderColour(colour)`: Sets the border color of the underlying gauge.
  - `SetRange(maxRange)`: Resets timers, `HistoryTracker`, and gauge maximum range.
  - `SetFormatString(formatString)`: Sets the text template shown over the gauge.
  - `SetValue(value)`: Updates the gauge value (respecting `updateIncrement` throttling), recalculates elapsed/remaining time, and redraws.
  - `SetStatus(message)`: Displays a custom status message on the gauge.
  - `ConvertMillisecondsToString(milliseconds)`: Formats milliseconds as `HH:MM:SS`.

---

### `GridListCtrl.py`

Virtual `wx.grid.Grid` subclass adapted to provide a `wx.ListCtrl`-like virtual report-view API with row selection, cell spanning, and `wx.ListEvent` emission.

- **`GridListCtrlTable(wx.grid.GridTableBase)`**
  - Virtual table backing `GridListCtrl` (`GetNumberRows`, `GetNumberCols`, `IsEmptyCell`, `GetValue`, `SetValue`, `GetColLabelValue`, `SetColLabelValue`), delegating cell text lookups to `grid.OnGetItemText(row, col)`.
- **`GridListCtrl(wx.grid.Grid)`**
  - `__init__(parent, id=wx.ID_ANY, style=0)`: Sets up the virtual table, row-only selection, hidden row labels, read-only cells, optional `wx.LC_HRULES`/`wx.LC_VRULES` grid lines, and double-click/right-click handlers.
  - `OnGetItemText(item, column)`: Virtual method meant to be overridden in subclasses to supply cell text on demand.
  - `GetItemText(item, col=0)`: Returns the text of a specific cell.
  - `InsertColumn(col, heading, format=wx.LIST_FORMAT_LEFT, width=-1)`: Adds a column header and optional width.
  - `DeleteAllItems()`: Clears all rows (`SetItemCount(0)`).
  - `SetItemCount(count)`: Resizes the virtual row count and refreshes the grid.
  - `GetItemCount()`: Returns the current row count.
  - `SetColumnWidth(col, width)` / `GetColumnWidth(col)`: Gets or sets a column's pixel width.
  - `GetNextItem(item, geometry=wx.LIST_NEXT_ALL, state=wx.LIST_STATE_SELECTED)`: Finds the next selected row index after `item`, or returns `-1`.
  - `IsSelected(row)` / `Select(row, on=1)`: Queries or updates row selection state.
  - `EnsureVisible(row)`: Scrolls the grid so `row` is visible.
  - `SetCellSpan(row, col, num_rows, num_cols)`: Sets row/column spanning for a cell.
  - `_OnGridCellDClick(event)` / `_OnGridCellRightClick(event)`: Translates grid mouse events into `wx.EVT_LIST_ITEM_ACTIVATED` and `wx.EVT_LIST_ITEM_RIGHT_CLICK` events.

---

### `HistoryTracker.py`

Bounded sliding-window time-series history buffer (using millisecond timestamps) used to estimate progress speed and remaining time.

- **`HistoryItem`**
  - `__init__(item, currentTime)`: Stores a deep copy of `item` along with its millisecond timestamp.
  - `GetItem()` / `GetTime()`: Returns a deep copy of the stored item or its timestamp.
- **`HistoryTracker`**
  - `__init__(maxItemCount=10, maxDuration=None)`: Configures maximum sample count and/or maximum time span (in ms).
  - `Add(item)`: Appends a timestamped `HistoryItem` and expires outdated samples.
  - `Expire()`, `ExpireHistoryItemCount()`, `ExpireHistoryItemDuration()`: Trims older entries that exceed the configured count or duration limits.
  - `FindAgedItem(maxAge)`: Finds the earliest sample within `maxAge` milliseconds of the most recent entry.
  - `GetHistory(maxAge=None)`: Returns `(duration_ms, firstItem, lastItem)` across the active history window.

---

### `ImagePanel.py`

`wx.Panel` that displays an image and automatically scales it to fit the panel while preserving its aspect ratio.

- **`ImagePanel(wx.Panel)`**
  - `__init__(parent, filename=None)`: Initializes wx image handlers, sets up a `wx.StaticBitmap`, binds resize events, and optionally loads `filename`.
  - `OnPanelResize(ev)`: Rescales the loaded `wx.Image` proportionally to fit the panel's current size.
  - `SetImage(newImage)`: Assigns a `wx.Image` object to the panel and triggers a resize/redraw.
  - `LoadFromFile(filename)`: Loads an image from a local file path.
  - `LoadFromURL(url)`: Downloads an image over HTTP(S) using `requests` and displays it.

---

### `ProcessingCache.py`

Persistent XML-backed object cache storing pickled Python objects (hex-encoded) alongside context metadata inside a `ConfigFile`.

- **Constant**: `KEY_PATH = '/Cache'`
- **`ProcessingCache`**
  - `__init__(filename='ProcessingCache.xml')`: Opens or creates the underlying XML cache file.
  - `KeyFullPath(key)` / `ContextFullPath(key)` / `Context2FullPath(key)`: Builds XML paths for a cached key's serialized data and context metadata.
  - `IsObjectCached(key)`: Returns `True` if cached data exists for `key`.
  - `ObjectFromCache(key)`: Retrieves, hex-decodes, and unpickles the cached object for `key` (or `None` if absent).
  - `ObjectToCache(key, obj, context, context2=None)`: Pickles and hex-encodes `obj`, saving it along with `context` (and optional `context2`).
  - `DeleteEntry(key)`: Removes the cached entry for `key`.

---

### `RarProcessor.py`

Subprocess wrapper around `unrar.exe` for inspecting and extracting files from `.rar` archives.

- `RunProcess(process, parameters)`: Executes an external process with arguments and returns stripped output lines from merged stdout/stderr.
- `GetListing(filename)`: Runs `unrar.exe la` on a `.rar` archive and returns a list of contained file paths (excluding directory entries).
- `Extract(rarFilename, sourceFilename, destinationFolder)`: Runs `unrar.exe e -o+` to extract `sourceFilename` from `rarFilename` into `destinationFolder` (overwriting existing files).

---

### `UtilityFunctions.py`

General-purpose filesystem, filename/path, human-readable size formatting, and non-GUI progress tracking utilities.

- `ListDirectory(rootFolder, validationFunction=None)`: Returns `(rootFolder, dirnames, filenames)` for a directory, optionally filtering files via `validationFunction(fullPath)`.
- `WalkDirectory(rootFolder, validationFunction=None)`: Recursively walks `rootFolder` in sorted order and returns a flat list of matching full file paths.
- `ExeFolderNewFilename(newFilename)`: Returns a path joining the running script's directory with `newFilename`.
- `FilenameExtension(fullPath)`: Returns the file extension without the leading dot (or `''` if none).
- `ExeFolderNewExtension(newExtension)`: Returns the running script's path with its file extension replaced by `newExtension`.
- `FullPathNewExtension(originalFullPath, newExtension)`: Returns `originalFullPath` with its file extension replaced by `newExtension`.
- `HumanVolume(value, unit='Bytes')`: Formats a numeric byte count into human-readable `Bytes`, `KB`, `MB`, or `GB`.
- `SafeFilename(filename, defaultReplacement='', customReplacements={})`: Replaces Windows-disallowed filename characters (`<>:"/\|?*`) using `customReplacements` or `defaultReplacement`.
- **`ProgressTracker`**: Non-GUI progress and ETA calculator backed by `HistoryTracker`.
  - `__init__(updateMilliSeconds=100, historyCount=100, historyDuration=10000)`: Sets throttling interval and history window parameters.
  - `Start()`: Initializes the start timestamp and history buffer.
  - `Set(value)`: Records the current progress value (throttled by `updateMilliSeconds`).
  - `Progress(maxValue, checkDelta=False)`: Returns a stats dictionary (`initial`, `current`, `elapsed`, `end`, `remaining`, `percentage`), or `None` if throttled or no progress has been recorded yet.
  - `DeltaToSeconds(delta)`: Converts a `datetime.timedelta` to float seconds.

---

### `Website.py`

HTTP page fetcher with BeautifulSoup HTML parsing and SHA-256 disk caching with configurable expiry.

- **`Website`**
  - `__init__(url)`: Initializes the wrapper with `baseURL`.
  - `SoupText(text)`: Parses raw HTML text/bytes into a `BeautifulSoup` document (`html.parser`).
  - `SoupPage(page)`: Parses a `requests.Response` object's content into a `BeautifulSoup` document.
  - `CacheFilename(url)` / `CacheFullPath(url)`: Computes the SHA-256 cache filename and full path under `<exe_dir>/Cache/<hostname>/`.
  - `CreateCacheFolder(cacheFullPath)`: Ensures the parent cache directory exists.
  - `GetPageFromCache(url, cacheExpiry)`: Returns cached page bytes if a cache file exists and is newer than `cacheExpiry` seconds; otherwise `None`.
  - `StorePageInCache(url, pageContents)`: Writes page bytes to the local disk cache.
  - `GetPage(url, cacheExpiry=0)`: Returns a page from disk cache (when `cacheExpiry > 0` and fresh) or downloads it via `requests.get`, optionally caching the response.
  - `JoinFolder(folder)`: Appends a trailing `/` if needed and joins `folder` onto `baseURL`.

---

### `WindowRestore.py`

Saves and restores a wxPython window's position and size in a `ConfigFile`, keyed by the current monitor desktop layout.

- `WindowOpened(window, configFile, rootKey=None)`: Reads the saved `X`, `Y`, `Width`, and `Height` from `configFile` for the current monitor layout and applies them to `window`.
- `WindowClosed(window, configFile, rootKey=None)`: Saves `window`'s current position (`X`, `Y`) and size (`Width`, `Height`) into `configFile` under the current monitor layout key.
- `GetItemKey(rootKey, itemKey)`: Combines `rootKey` and `itemKey` into a `/`-separated config path.
- `GetBaseKey(rootKey, configFile)`: Builds the monitor-layout-specific base config path (e.g., `/MonitorLayout_<layout>` or `/<rootKey>/MonitorLayout_<layout>`).
- `GetMonitorLayout()`: Queries virtual desktop dimensions via `tkinter` and returns a layout identifier string.

---

### `xisf.py`

Vendored third-party encoder/decoder for PixInsight's Extensible Image Serialization Format (XISF 1.0 monolithic files) — *XISF Python Module v0.9.1* by Sergio Díaz (`github.com/sergio-dr/xisf`), licensed under **GNU GPL v3**.

- **`XISF`**
  - `__init__(fname)`: Opens a monolithic XISF file and parses its XML header and image/file metadata.
  - `get_images_metadata()`: Returns a list of metadata dictionaries describing each `<Image>` block (geometry, data type, FITS keywords, XISF properties, compression, etc.).
  - `get_file_metadata()`: Returns a dictionary of file-level `<Metadata>` XISF properties.
  - `get_metadata_xml()`: Returns the parsed XML header as an `xml.etree.ElementTree.Element`.
  - `read_image(n=0, data_format='channels_last')`: Reads and decompresses image `n` as a NumPy `ndarray` (`channels_last` or `channels_first`).
  - `XISF.read(fname, n=0, image_metadata={}, xisf_metadata={})`: Static convenience method to read image `n` and populate metadata dicts in one call.
  - `XISF.write(fname, im_data, creator_app=None, image_metadata={}, xisf_metadata={}, codec=None, shuffle=False, level=None)`: Static method that writes a NumPy image array and metadata to a monolithic XISF file with optional `zlib`, `lz4`, or `lz4hc` compression and byte shuffling.

---

### `Youtube.py`

Data model classes and helpers for parsing YouTube Music API (`ytmusicapi`) dictionary responses for artists, tracks, and playlists.

- `SafeDictGet(dictionary, key, default=None)`: Safely reads `dictionary[key]`, returning `default` if the key is missing or an error occurs.
- `DurationStrToSeconds(durationStr)`: Helper intended to convert an `MM:SS` duration string into total seconds.
- **`YoutubeArtist`**
  - `ParseFromYTMusicAPI(artist)`: Populates artist `id` and `name` from a `ytmusicapi` dictionary.
  - `GetName()` / `GetID()` / `__str__()`: Accessors and string representation for the artist.
- **`YoutubeTrack`**
  - `ParseFromYTMusicAPI(track)`: Populates `videoId`, `setVideoId`, `artists` (`YoutubeArtist` list), `title`, `duration_seconds`, and `thumbnails` from a `ytmusicapi` dictionary.
  - `GetVideoID()`, `GetSetVideoID()`, `GetTitle()`, `GetDuration()`, `GetArtist(index=0)`, `GetArtistCount()`, `GetThumbnail(index=0)`, `GetThumbnailCount()`, `__str__()`: Accessors and summary string representation for the track.
- **`YoutubePlaylist`**
  - `ParseSummaryFromYTMusicAPI(playlist)`: Populates playlist `title` and `playlistId` from a summary dictionary.
  - `ParseDetailFromYTMusicAPI(playlist)`: Populates the playlist's `YoutubeTrack` list from a detailed playlist dictionary.
  - `GetTrackCount()`, `GetTrack(index)`, `GetTitle()`, `GetID()`, `__str__()`: Accessors and multi-line string representation for the playlist.

---

## License

This library is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

> **Third-party notice:** `xisf.py` is Copyright (C) 2021–2022 Sergio Díaz and is distributed under the **GNU General Public License v3.0** (see the header in `xisf.py`).
