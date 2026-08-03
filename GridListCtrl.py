import wx
import wx.grid

class GridListCtrlTable(wx.grid.GridTableBase):
	def __init__(self, grid):
		super().__init__()
		self._grid = grid
		self._rows = 0
		self._cols = 0
		self._colLabels = {}

	def GetNumberRows(self):
		return self._rows

	def GetNumberCols(self):
		return self._cols

	def IsEmptyCell(self, row, col):
		return False

	def GetValue(self, row, col):
		return self._grid.OnGetItemText(row, col)

	def SetValue(self, row, col, value):
		pass

	def GetColLabelValue(self, col):
		if col in self._colLabels:
			return self._colLabels[col]
		return super().GetColLabelValue(col)

	def SetColLabelValue(self, col, value):
		self._colLabels[col] = value


class GridListCtrl(wx.grid.Grid):
	def __init__(self, parent, id=wx.ID_ANY, style=0):
		super().__init__(parent, id=id, style=style)
		
		self._table = GridListCtrlTable(self)
		self.SetTable(self._table, takeOwnership=True)
		
		# Set row selection mode
		self.SetSelectionMode(wx.grid.Grid.GridSelectRows)
		
		# Hide row labels on the left to look like a standard report ListCtrl
		self.SetRowLabelSize(0)
		self.SetColLabelSize(25)
		
		# Disable inline cell editing
		self.EnableEditing(False)
		
		# Configure grid lines (horizontal and vertical rules)
		h_rules = bool(style & wx.LC_HRULES)
		v_rules = bool(style & wx.LC_VRULES)
		self.EnableGridLines(h_rules or v_rules)
		
		# Set cell focus highlight to 0 width to mimic ListCtrl selection highlight
		self.SetCellHighlightPenWidth(0)
		self.SetCellHighlightROPenWidth(0)
		
		# Bind grid events to wrap and dispatch ListEvents
		self.Bind(wx.grid.EVT_GRID_CELL_LEFT_DCLICK, self._OnGridCellDClick)
		self.Bind(wx.grid.EVT_GRID_CELL_RIGHT_CLICK, self._OnGridCellRightClick)

	def OnGetItemText(self, item, column):
		# Intended to be overridden by subclasses (similar to wx.ListCtrl virtual layout)
		return ""

	def GetItemText(self, item, col=0):
		return self._table.GetValue(item, col)

	def InsertColumn(self, col, heading, format=wx.LIST_FORMAT_LEFT, width=-1):
		old_cols = self._table.GetNumberCols()
		if col >= old_cols:
			diff = col - old_cols + 1
			self._table._cols += diff
			msg = wx.grid.GridTableMessage(self._table, wx.grid.GRIDTABLE_NOTIFY_COLS_APPENDED, diff)
			self.ProcessTableMessage(msg)
			
		self.SetColLabelValue(col, heading)
		if width > 0:
			self.SetColSize(col, width)
		elif width in [-1, -2]: # wx.LIST_AUTOSIZE, wx.LIST_AUTOSIZE_USEHEADER
			self.AutoSizeColumn(col)

	def DeleteAllItems(self):
		self.SetItemCount(0)

	def SetItemCount(self, count):
		old_rows = self._table.GetNumberRows()
		self._table._rows = count
		
		if count > old_rows:
			msg = wx.grid.GridTableMessage(self._table, wx.grid.GRIDTABLE_NOTIFY_ROWS_APPENDED, count - old_rows)
			self.ProcessTableMessage(msg)
		elif count < old_rows:
			msg = wx.grid.GridTableMessage(self._table, wx.grid.GRIDTABLE_NOTIFY_ROWS_DELETED, old_rows - count)
			self.ProcessTableMessage(msg)
			
		self.ForceRefresh()

	def SetColumnWidth(self, col, width):
		if width in [-1, -2]: # wx.LIST_AUTOSIZE, wx.LIST_AUTOSIZE_USEHEADER
			self.AutoSizeColumn(col)
		else:
			self.SetColSize(col, width)

	def GetColumnWidth(self, col):
		return self.GetColSize(col)

	def GetNextItem(self, item, geometry=wx.LIST_NEXT_ALL, state=wx.LIST_STATE_SELECTED):
		total_rows = self.GetNumberRows()
		start = item + 1
		if start < 0:
			start = 0
		for r in range(start, total_rows):
			if self.IsInSelection(r, 0):
				return r
		return -1

	def GetItemCount(self):
		return self.GetNumberRows()

	def IsSelected(self, row):
		return self.IsInSelection(row, 0)

	def Select(self, row, on=1):
		if on:
			self.SelectRow(row, addToSelected=True)
		else:
			self.DeselectRow(row)

	def EnsureVisible(self, row):
		self.MakeCellVisible(row, 0)

	def SetCellSpan(self, row, col, num_rows, num_cols):
		self.SetCellSize(row, col, num_rows, num_cols)

	def _OnGridCellDClick(self, event):
		row = event.GetRow()
		list_event = wx.ListEvent(wx.wxEVT_LIST_ITEM_ACTIVATED, self.GetId())
		list_event.SetEventObject(self)
		list_event.SetIndex(row)
		self.GetEventHandler().ProcessEvent(list_event)
		event.Skip()

	def _OnGridCellRightClick(self, event):
		row = event.GetRow()
		if not self.IsSelected(row):
			self.SelectRow(row)
		list_event = wx.ListEvent(wx.wxEVT_LIST_ITEM_RIGHT_CLICK, self.GetId())
		list_event.SetEventObject(self)
		list_event.SetIndex(row)
		self.GetEventHandler().ProcessEvent(list_event)
		event.Skip()
