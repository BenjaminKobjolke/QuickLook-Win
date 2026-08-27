# Author: Salvador Guerrero
# Repository: https://github.com/ObjSal/QuickLook-Win
from fman import DirectoryPaneCommand, show_alert
from fman.url import splitscheme, as_human_readable
import subprocess
import shutil
import os

_INSTALL_HINT = (
	'QuickLook is not installed.\n\n'
	'Download it from:\nhttps://github.com/QL-Win/QuickLook/releases'
)

class quicklook(DirectoryPaneCommand):
	def __call__(self):
		chosen_files = self.get_chosen_files()
		if not chosen_files:
			return
		# ponytail: two known locations + PATH (covers Store alias); add more if a new installer shows up
		ql_path = shutil.which('QuickLook') or next(
			(p for p in (
				os.path.expandvars(r'%LOCALAPPDATA%\Programs\QuickLook\QuickLook.exe'),
				os.path.expandvars(r'%ProgramFiles%\QuickLook\QuickLook.exe'),
			) if os.path.isfile(p)), None
		)
		if not ql_path:
			show_alert(_INSTALL_HINT)
			return
		try:
			subprocess.run([ql_path, as_human_readable(chosen_files[0])])
		except OSError:
			show_alert(_INSTALL_HINT)
