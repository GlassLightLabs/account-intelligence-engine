"""Errors the command line reports as one plain line. Kept here, away from pandas and openpyxl, so commands that
only read the account folder can start without loading either."""


class IngestError(Exception):
    """The input files can't be analyzed as they are."""


class GateError(Exception):
    """A step was asked for before the validation it depends on passed."""
