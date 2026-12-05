# Durgalaxmi STEAM Club Backend

Django REST API and Django Admin for the Durgalaxmi STEAM Club website.

## Content management

Open the Django Admin at `/admin/` and sign in with an admin account.

### Team

Use **Team → Team members → Add team member**.

- **Executive Team**: choose section `Executive Team`, enter the member's full name and position, add an introduction, photo, and any social links.
- **Advisory Committee (सलाहकार समिति)**: choose section `Advisory Committee`, enter the full name and designation, add a biography and photo.
- Set **Display order** to control the order within each section. Lower numbers appear first.
- Keep **Active** enabled to show the profile on the public website. Inactive profiles remain stored in Admin but are hidden from the API.

### News

Use **News → News articles → Add news article**.

1. Enter a title, category, short summary, and full article content.
2. Optionally upload a cover image and add its alt text.
3. Optionally add a source/publisher name and source URL.
4. Set a publish date and time. Nepal time is used by the project settings.
5. Set **Status** to **Published** to make the article public. Draft and archived articles remain hidden. A published article with a future publish date stays hidden until that time.
6. Enable **Featured** to place the article at the top of the News page.

## Public API endpoints

All public Team and News endpoints are read-only. Create, edit, publish, archive, and delete content through Django Admin.

| Endpoint | Description |
| --- | --- |
| `GET /api/team/members/` | Active executive and advisory members |
| `GET /api/team/members/?section=executive` | Active Executive Team profiles |
| `GET /api/team/members/?section=advisory` | Active Advisory Committee profiles |
| `GET /api/news/articles/` | Published news articles |
| `GET /api/news/articles/?featured=true` | Featured news articles |
| `GET /api/news/articles/?category=Achievement` | Filter news by category |
| `GET /api/news/articles/{slug}/` | One published article |

The News API also supports DRF search using `?search=term`.

## Deployment and migrations

The Render build script runs:

```bash
python manage.py collectstatic --no-input
python manage.py migrate
```

The Team and News initial migrations are included in this repository and are applied as part of the next successful Render deployment after the changes are merged.

User-uploaded Team and News images use Cloudinary-backed storage, consistent with the existing Gallery app. Keep the Cloudinary connection configured in the Render environment; never commit Cloudinary credentials to the repository.
