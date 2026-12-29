import unittest
from types import SimpleNamespace

import wx

from golumn.App import SQLiteGrid


class NumberGrid(SQLiteGrid):
    def init_table(self, src, dialect=None):
        self.table = SimpleNamespace(column_types=['integer'])
        self.CreateGrid(3, 1)
        for row, value in enumerate(['10', '20', '30']):
            self.SetCellValue(row, 0, value)


class GridAggregateTest(unittest.TestCase):
    def test_range_to_single_cell_and_cursor_movement(self):
        app = wx.GetApp() or wx.App(False)
        frame = wx.Frame(None)
        self.addCleanup(frame.Destroy)
        frame.ch_delimiter = wx.Choice(frame)
        updates = []
        frame.set_aggregate_text = updates.append
        grid = NumberGrid(frame, None)
        app.ProcessPendingEvents()

        grid.SelectBlock(0, 0, 1, 0)
        app.ProcessPendingEvents()
        self.assertEqual(updates[-1], 'sum: 30 | count: 2 | avg: 15.0')

        grid.ClearSelection()
        grid.SetGridCursor(2, 0)
        app.ProcessPendingEvents()
        self.assertEqual(updates[-1], 'sum: 30 | count: 1 | avg: 30.0')

        grid.MoveCursorUp(False)
        app.ProcessPendingEvents()
        self.assertEqual(updates[-1], 'sum: 20 | count: 1 | avg: 20.0')
