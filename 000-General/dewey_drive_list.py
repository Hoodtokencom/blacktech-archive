#!/usr/bin/env python3
"""
Paginated Drive folder listing — shared helper for the Dewey pipeline.

The `google_api.py drive search --raw-query --max N` CLI path sets
`pageSize=N` with NO pageToken loop, and Google Drive hard-caps pageSize
at 1000. Any section folder holding more than 1000 files is therefore
UNLISTABLE past the first 1000 — every file past the cap stays invisible
to dewey_brain_pull.py forever while the report says "in sync (1000 files)".
Section 692-Auxiliary_Practices on Drive has 5,543 files (verified
2026-11-13), so ~4,543 of them were structurally unreachable.

This module walks nextPageToken pages so a listing is COMPLETE. It reuses
google_api.py's get_credentials()/build_service() (same token file, same
refresh-write-back) by importing the module from its path — no duplicate auth.

Usage (as a module):
    sys.path.insert(0, '/home/allenai/blacktech_brain/000-General')
    from dewey_drive_list import list_drive_files_complete
    files = list_drive_files_complete(folder_id)   # -> [{id,name,mimeType,...}]

CLI (probe):
    python3 dewey_drive_list.py <FOLDER_ID> [...]   # prints count per folder
"""

import importlib.util
import os
import sys

_GAPI_PATH = (
    "/home/allenai/.hermes/profiles/derrell-black/skills/productivity/"
    "google-workspace/scripts/google_api.py"
)
_PAGE = 1000  # Drive's hard pageSize ceiling


def _load_gapi():
    """Import google_api.py as a module so we reuse its canonical auth."""
    spec = importlib.util.spec_from_file_location("dewey_gapi", _GAPI_PATH)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load module spec from {_GAPI_PATH}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def list_drive_files_complete(folder_id, timeout_s=None):
    """List ALL non-trashed files in a Drive folder, following pageToken.

    Returns the file list, or None when the listing FAILED (same contract
    as dewey_brain_pull.list_drive_files: a failed listing is NOT an empty
    folder and must never be scored as "in sync").
    """
    gapi = _load_gapi()
    try:
        service = gapi.build_service("drive", "v3")
    except SystemExit as exc:
        print(f"  ⚠️  Drive auth failed: exit {exc.code}", file=sys.stderr)
        return None
    except Exception as exc:
        print(f"  ⚠️  Drive service build failed: {exc}", file=sys.stderr)
        return None

    all_files = []
    page_token = None
    while True:
        try:
            resp = (
                service.files()
                .list(
                    q=f"'{folder_id}' in parents and trashed = false",
                    pageSize=_PAGE,
                    fields="nextPageToken, files(id, name, mimeType)",
                    pageToken=page_token,
                )
                .execute()
            )
        except Exception as exc:
            print(f"  ⚠️  Drive listing failed for folder {folder_id}: {exc}",
                  file=sys.stderr)
            return None
        batch = resp.get("files", [])
        all_files.extend(batch)
        page_token = resp.get("nextPageToken")
        if not page_token:
            break
    return all_files


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    for fid in sys.argv[1:]:
        files = list_drive_files_complete(fid)
        if files is None:
            print(f"❌ listing FAILED for {fid}")
            sys.exit(2)
        print(f"✅ {fid}: {len(files)} file(s)")
    print("done")


if __name__ == "__main__":
    main()
