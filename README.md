# Durgalaxmi STEAM Club Backend

Django REST API and Django Admin for the Durgalaxmi STEAM Club website.

## Content management

Open the Django Admin at `/admin/` and sign in with an admin account.

### Team

Use **Team → Team members → Add team member**.

- **Executive Team**: choose section `Executive Team`, enter the member's full name and position, add an introduction, photo, and any social links.
- **Advisory Committee (सलाहकार समिति)**: choose section `Advisory Committee`, enter the full name and designation, add a biography and photo.
- Set **Display order** to control the order within each section. Lower numbers appear first.
- Keep **Active** enabled to show the profile on the public website.

### News

Use **News → News articles → Add news article**.

1. Enter a title, category, short summary, and full article content.
2. Optionally upload a cover image and add its alt text.
3. Optionally add a source/publisher name and source URL.
4. Set a publish date and time. Nepal time is used by the project settings.
5. Set **Status** to **Published** to make the article public. Draft and archived articles remain hidden.
6. Enable **Featured** to place the article at the top of the News page.

### Homepage videos

Use **Website content → Homepage videos → Add homepage video**.

- Choose **Homepage background video** for the full-width hero background.
- Choose **Featured video slide** for the editorial video slides shown below “Five Disciplines. One Shared Vision.”
- Upload a real video. A poster image is optional and is used before playback or as a visual fallback.
- Add a short title and description. Button text and URL are optional.
- Set **Display order** (lower numbers appear first) and keep **Active** enabled to publish.
- The homepage API returns only the first active Hero video and up to the first two active Featured videos. If no suitable record is active, the frontend should hide the video area or use its image fallback.

Videos and images use Cloudinary-backed storage. Keep the Cloudinary connection configured in the Render environment; never commit Cloudinary credentials.

### Projects

Use **Website content → Projects → Add project**.

- Enter the title, category, short summary, and full description.
- Choose the stage: **New project**, **In progress**, or **Completed**.
- Upload a cover image and, optionally, a project video.
- Add technologies, participating students, project lead, outcome, dates, and demo/source-code links when available.
- Add more photographs through the inline **Project images** section.
- Enable **Featured** to prioritize the project. Set **Display order** to control its position.
- Keep **Active** enabled to publish the project. Inactive projects remain in Admin but are hidden from the public API.

## Public API endpoints

Homepage video and project endpoints are read-only. Create and edit records through Django Admin.

| Endpoint | Description |
| --- | --- |
| `GET /api/homepage/videos/?placement=hero` | First active homepage background video |
| `GET /api/homepage/videos/?placement=featured` | Up to two active featured video slides |
| `GET /api/projects/` | Active projects |
| `GET /api/projects/{slug}/` | One active project by slug |
| `GET /api/projects/?category=Robotics` | Filter projects by category |
| `GET /api/projects/?stage=in_progress` | Filter projects by stage |
| `GET /api/projects/?featured=true` | Featured projects |
| `GET /api/projects/?search=Arduino` | Search title, description, category, technologies, and team |

Existing endpoints:

| Endpoint | Description |
| --- | --- |
| `GET /api/team/members/` | Active executive and advisory members |
| `GET /api/news/articles/` | Published news articles |
| `GET /api/gallery/gallery/` | Gallery images |
| `GET /api/events/` | Active events |

## Deployment and migrations

The Render build script runs:

```bash
python manage.py collectstatic --no-input
python manage.py migrate
```

The new `sitecontent` migration is applied automatically on the next successful backend deployment. If Render auto-deploy is disabled, deploy the backend manually after merging the changes.

User-uploaded media uses Cloudinary-backed storage. Never commit Cloudinary credentials to the repository.
