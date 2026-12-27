"""
Test the 'commands.dist' module.
"""

# built-in
from zipfile import ZipFile

# internal
from tests.resources import resource

# module under test
from yambs import PKG_NAME
from yambs.entry import main as yambs_main


def test_dist_command_basic(capsys):
    """Check that 'dist' lists each archived file once in both modes."""

    for scenario in ["sample", "native"]:
        root = resource("scenarios", scenario)
        for flags in (["-s"], []):
            assert yambs_main([PKG_NAME, "-C", str(root), "dist", *flags]) == 0

            lines = capsys.readouterr().out.splitlines()
            listed = [line for line in lines if line.startswith("Including ")]
            with ZipFile(next(root.joinpath("dist").glob("*.zip"))) as archive:
                expected = [
                    f"Including '{item.filename}'."
                    for item in archive.infolist()
                    if not item.is_dir()
                ]
            assert sorted(listed) == sorted(expected)
