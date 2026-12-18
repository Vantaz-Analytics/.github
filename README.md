# .github

Organization-wide files for [Vantaz Analytics](https://github.com/Vantaz-Analytics).

GitHub reads this repository by its name, so it must stay `.github` on GitHub.

## Contents

| Path | Purpose |
|---|---|
| [`profile/README.md`](profile/README.md) | Public profile shown on the organization page |
| [`profile/assets/`](profile/assets) | Banners (dark and light) and the Vantaz Analytics logo used by the profile |
| [`scripts/make_banner.py`](scripts/make_banner.py) | Generates both banners; edit it and run it instead of editing the SVGs by hand |

## Editing the profile

1. Create a branch from `main` (for example `docs/profile-update`).
2. Edit `profile/README.md` and preview it on GitHub.
3. To change the banner, edit `scripts/make_banner.py` and run
   `python3 scripts/make_banner.py profile/assets`.
4. Open a pull request with a Conventional Commits title, such as
   `docs(profile): add services section`.

Everything in `profile/README.md` is public: do not name clients or projects without
their approval.
