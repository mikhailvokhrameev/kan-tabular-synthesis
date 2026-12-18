# Legacy transfer

The `legacy-1.0` tag identifies the filtered legacy main branch, based on source commit `c357372467e9c2fbe294f17002288ebc52da39c0`. Only that branch's ancestry was imported; no other source branches, tags, stashes, Git LFS objects or working-tree files were transferred. The original repository was not rewritten.

The transfer was prepared in a separate clone using `git filter-repo`, retaining Python source, Markdown, `.gitignore`, `requirements.txt`, and license files. Commit authors and messages were preserved; commits emptied by filtering were dropped. Removing files and changing ancestry changes Git object hashes. Historical Markdown is retained as documentation, not evidence that excluded artifacts are available.

All datasets and CSV outputs, serialized models and checkpoints (including any containing a training TensorDataset), notebooks and their outputs, plots, presentation files, bytecode, historical analysis reports, and all other unverified artifacts were excluded from every imported commit. No model or binary artifact was approved for transfer. This conservative policy also removes the entire `presentation/` directory, rather than trying to inspect its contents. No Git LFS pointers are included in the imported history.

Verification consisted of examining all reachable imported file paths and blob types, checking for Git LFS pointers and forbidden file types, comparing the retained final Python source and legacy license with the source commit, and compiling the final Python files. These checks cover known paths and formats, but cannot prove that arbitrary text contains no embedded records. No model training or data-dependent evaluation was performed because the required datasets and models are intentionally absent.

The ignore rules reduce accidental inclusion of common datasets, notebooks, checkpoints, and the original artifact directories. They are not a security boundary: before adding files or publishing new history, inspect staged content and all new commits for training records, embedded outputs, serialized objects, and other sensitive artifacts. Avoid force-adding ignored files; review any exception before committing it.
