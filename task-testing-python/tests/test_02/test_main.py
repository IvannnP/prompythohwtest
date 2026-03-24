import os
import pytest
import tempfile
from tree_utils_02.tree_opener import TreeOpener, remove_empty_dirs


@pytest.fixture
def temp_tree(tmp_path):
    """Create a temporary directory tree for testing."""
    # Structure:
    # tmp_path/
    #   file1.txt
    #   subdir1/
    #     file2.txt
    #     subdir2/
    #       file3.txt
    #   emptydir/
    (tmp_path / 'file1.txt').write_text('content1')
    subdir1 = tmp_path / 'subdir1'
    subdir1.mkdir()
    (subdir1 / 'file2.txt').write_text('content2')
    subdir2 = subdir1 / 'subdir2'
    subdir2.mkdir()
    (subdir2 / 'file3.txt').write_text('content3')
    (tmp_path / 'emptydir').mkdir()
    return tmp_path


class TestTreeOpener:
    def test_walk_files_only(self, temp_tree):
        opener = TreeOpener(str(temp_tree), with_dir=False)
        result = opener.run()
        assert str(temp_tree / 'file1.txt') in result
        assert str(temp_tree / 'subdir1' / 'file2.txt') in result
        assert str(temp_tree / 'subdir1' / 'subdir2' / 'file3.txt') in result

    def test_walk_with_dirs(self, temp_tree):
        opener = TreeOpener(str(temp_tree), with_dir=True)
        result = opener.run()
        assert str(temp_tree) in result
        assert str(temp_tree / 'subdir1') in result
        assert str(temp_tree / 'subdir1' / 'subdir2') in result

    def test_walk_files_sorted(self, temp_tree):
        opener = TreeOpener(str(temp_tree), with_dir=False)
        result = opener.run()
        # emptydir comes before file1.txt alphabetically (no files inside emptydir)
        assert result.index(str(temp_tree / 'file1.txt')) < result.index(
            str(temp_tree / 'subdir1' / 'file2.txt')
        )

    def test_walk_invalid_dir(self, tmp_path):
        opener = TreeOpener(str(tmp_path / 'nonexistent'))
        with pytest.raises(ValueError):
            opener.run()

    def test_run_calls_walk(self, temp_tree):
        opener = TreeOpener(str(temp_tree))
        result = opener.run()
        assert isinstance(result, list)

    def test_empty_directory(self, tmp_path):
        opener = TreeOpener(str(tmp_path), with_dir=False)
        result = opener.run()
        assert result == []

    def test_single_file(self, tmp_path):
        (tmp_path / 'only.txt').write_text('hello')
        opener = TreeOpener(str(tmp_path), with_dir=False)
        result = opener.run()
        assert result == [str(tmp_path / 'only.txt')]


class TestRemoveEmptyDirs:
    def test_removes_empty_dirs(self, tmp_path):
        empty = tmp_path / 'empty1'
        empty.mkdir()
        remove_empty_dirs(str(tmp_path))
        assert not empty.exists()

    def test_keeps_dirs_with_files(self, tmp_path):
        nonempty = tmp_path / 'nonempty'
        nonempty.mkdir()
        (nonempty / 'file.txt').write_text('data')
        remove_empty_dirs(str(tmp_path))
        assert nonempty.exists()

    def test_returns_removed_list(self, tmp_path):
        empty = tmp_path / 'empty'
        empty.mkdir()
        removed = remove_empty_dirs(str(tmp_path))
        assert str(empty) in removed

    def test_nested_empty_dirs(self, tmp_path):
        outer = tmp_path / 'outer'
        outer.mkdir()
        inner = outer / 'inner'
        inner.mkdir()
        remove_empty_dirs(str(tmp_path))
        assert not inner.exists()
        assert not outer.exists()

    def test_root_not_removed(self, tmp_path):
        empty = tmp_path / 'sub'
        empty.mkdir()
        remove_empty_dirs(str(tmp_path))
        assert tmp_path.exists()

    def test_no_empty_dirs(self, tmp_path):
        nonempty = tmp_path / 'nonempty'
        nonempty.mkdir()
        (nonempty / 'file.txt').write_text('data')
        removed = remove_empty_dirs(str(tmp_path))
        assert removed == []
