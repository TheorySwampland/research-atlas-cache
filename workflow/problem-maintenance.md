# Problem Maintenance

Keep the problem directories in step with the [Physics Atlas](https://github.com/yuriever/theoretical-physics-research-atlas) through `PROBLEM.toml`.

* Add a problem with an entry in `PROBLEM.toml`: the directory is the four-digit ID followed by the Atlas slug, with regular plurals made singular; the title is the heading of the Atlas file; the commit is the Atlas commit of the snapshot.
* Refresh a problem by updating its `commit`; find changed problems with `git log <commit>..origin/main -- research/problems` in the local Atlas clone, and mention in the commit message that earlier attempts used the previous statement.
* After changing `PROBLEM.toml`, or to update the attempt count after new attempts, run `uv run script/problem.py sync` and then `check`, and commit `PROBLEM.toml`, `PROBLEM.out.md` and the changed problem directories.
