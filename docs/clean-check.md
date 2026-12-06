# Clean-copy verification — December 5, 2026

Source version: 995ebf603f20032e949794852df92722c71576d2.
A local Git clone was made in an isolated work folder, without copying .env,
node_modules, .venv, or the working database. It initially checked 689eac1 and
then fetched/checked out the final source version above after timing changes.
The clone's origin was the local source repository, not a downloaded GitHub
clone; both GitHub and local source commit ids are verified separately.

Fresh dependencies were installed from backend/requirements-lock.txt and the
frontend package-lock.json. No new package choice was introduced. Python 3.13.4,
Node 25.6.0 and npm 11.8.0 were used on this Mac.

Commands:

```sh
python3 -m venv backend/.venv
backend/.venv/bin/python -m pip install -r backend/requirements-lock.txt
npm --prefix frontend ci
PYTHONPATH=backend backend/.venv/bin/python -W error::ResourceWarning -m unittest discover -s backend/tests -v
npm --prefix frontend test
npm --prefix frontend run build
npm --prefix frontend audit
```

Results: 17 backend tests and 5 frontend tests passed on the final code version;
production build passed. npm audit reported zero known vulnerabilities during
fresh installation and the baseline audit. The backend started without a key,
reported live_configured=false, and created a fresh database. A browser at
port 5175 showed empty history, then saved and displayed a stopped fictional
session. The normal API port was used temporarily for that browser check and
the original service was restored afterward. Screenshot: evidence/clean-copy.png.
A final-version fresh database also passed HTTP checks on isolated port 8002.

This establishes reproducibility on the current Mac with these runtimes. It
does not establish compatibility with every operating system or screen reader.
The optional live-provider key must be configured separately by another user;
it is deliberately absent from a clean checkout. The app works in mock mode
without it. No secrets or runtime databases are in the source archive.

The final fresh-database HTTP check also saved and returned entry_ms and
delay_ms independently. See evidence/clean-copy-result.json. The original
working database and service were preserved and restored.
