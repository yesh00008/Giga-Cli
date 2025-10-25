from pathlib import Path

from inline_snapshot import snapshot


def test_pyinstaller_datas():
    from giga_cli.utils.pyinstaller import datas

    project_root = Path(__file__).parent.parent
    datas = [(str(Path(path).relative_to(project_root)), dst) for path, dst in datas]

    assert sorted(datas) == snapshot(
        [
            (
                ".venv/lib/python3.13/site-packages/dateparser/data/dateparser_tz_cache.pkl",
                "dateparser/data",
            ),
            (
                ".venv/lib/python3.13/site-packages/fastmcp/../fastmcp-2.12.5.dist-info/INSTALLER",
                "fastmcp/../fastmcp-2.12.5.dist-info",
            ),
            (
                ".venv/lib/python3.13/site-packages/fastmcp/../fastmcp-2.12.5.dist-info/METADATA",
                "fastmcp/../fastmcp-2.12.5.dist-info",
            ),
            (
                ".venv/lib/python3.13/site-packages/fastmcp/../fastmcp-2.12.5.dist-info/RECORD",
                "fastmcp/../fastmcp-2.12.5.dist-info",
            ),
            (
                ".venv/lib/python3.13/site-packages/fastmcp/../fastmcp-2.12.5.dist-info/REQUESTED",
                "fastmcp/../fastmcp-2.12.5.dist-info",
            ),
            (
                ".venv/lib/python3.13/site-packages/fastmcp/../fastmcp-2.12.5.dist-info/WHEEL",
                "fastmcp/../fastmcp-2.12.5.dist-info",
            ),
            (
                ".venv/lib/python3.13/site-packages/fastmcp/../fastmcp-2.12.5.dist-info/entry_points.txt",
                "fastmcp/../fastmcp-2.12.5.dist-info",
            ),
            (
                ".venv/lib/python3.13/site-packages/fastmcp/../fastmcp-2.12.5.dist-info/licenses/LICENSE",
                "fastmcp/../fastmcp-2.12.5.dist-info/licenses",
            ),
            (
                "src/giga_cli/CHANGELOG.md",
                "giga_cli",
            ),
            ("src/giga_cli/agents/koder/README.md", "giga_cli/agents/koder"),
            (
                "src/giga_cli/agents/koder/agent.yaml",
                "giga_cli/agents/koder",
            ),
            (
                "src/giga_cli/agents/koder/sub.yaml",
                "giga_cli/agents/koder",
            ),
            ("src/giga_cli/agents/koder/system.md", "giga_cli/agents/koder"),
            ("src/giga_cli/deps/bin/rg", "giga_cli/deps/bin"),
            ("src/giga_cli/prompts/compact.md", "giga_cli/prompts"),
            ("src/giga_cli/prompts/init.md", "giga_cli/prompts"),
            (
                "src/giga_cli/tools/bash/bash.md",
                "giga_cli/tools/bash",
            ),
            (
                "src/giga_cli/tools/dmail/dmail.md",
                "giga_cli/tools/dmail",
            ),
            (
                "src/giga_cli/tools/file/glob.md",
                "giga_cli/tools/file",
            ),
            (
                "src/giga_cli/tools/file/grep.md",
                "giga_cli/tools/file",
            ),
            (
                "src/giga_cli/tools/file/patch.md",
                "giga_cli/tools/file",
            ),
            (
                "src/giga_cli/tools/file/read.md",
                "giga_cli/tools/file",
            ),
            (
                "src/giga_cli/tools/file/replace.md",
                "giga_cli/tools/file",
            ),
            (
                "src/giga_cli/tools/file/write.md",
                "giga_cli/tools/file",
            ),
            (
                "src/giga_cli/tools/task/task.md",
                "giga_cli/tools/task",
            ),
            (
                "src/giga_cli/tools/think/think.md",
                "giga_cli/tools/think",
            ),
            (
                "src/giga_cli/tools/todo/set_todo_list.md",
                "giga_cli/tools/todo",
            ),
            (
                "src/giga_cli/tools/web/fetch.md",
                "giga_cli/tools/web",
            ),
            (
                "src/giga_cli/tools/web/search.md",
                "giga_cli/tools/web",
            ),
        ]
    )


def test_pyinstaller_hiddenimports():
    from giga_cli.utils.pyinstaller import hiddenimports

    assert sorted(hiddenimports) == snapshot(
        [
            "giga_cli.tools",
            "giga_cli.tools.bash",
            "giga_cli.tools.dmail",
            "giga_cli.tools.file",
            "giga_cli.tools.file.glob",
            "giga_cli.tools.file.grep",
            "giga_cli.tools.file.patch",
            "giga_cli.tools.file.read",
            "giga_cli.tools.file.replace",
            "giga_cli.tools.file.write",
            "giga_cli.tools.mcp",
            "giga_cli.tools.task",
            "giga_cli.tools.test",
            "giga_cli.tools.think",
            "giga_cli.tools.todo",
            "giga_cli.tools.utils",
            "giga_cli.tools.web",
            "giga_cli.tools.web.fetch",
            "giga_cli.tools.web.search",
        ]
    )
