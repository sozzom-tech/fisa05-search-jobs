import requests
import time

README_PATH = "README.md"

def fetch_jobs():
    url = "https://remotive.io/api/remote-jobs?search=python"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    return data.get('jobs', [])

def generate_readme(jobs):
    header = "# 🐍 Python Remote Jobs (Top 5)\n\n"
    lines = []
    for job in jobs[:5]:
        line = f"- **{job['title']}** at *{job['company_name']}* ({job['candidate_required_location']})\n  [Apply here]({job['url']})"
        lines.append(line)
    content = header + "\n".join(lines)
    return content

def update_readme():
    try:
        jobs = fetch_jobs()
        readme_content = generate_readme(jobs)
        with open(README_PATH, "w", encoding="utf-8") as f:
            f.write(readme_content)
        print(f"README.md updated at {time.strftime('%Y-%m-%d %H:%M:%S')}")
    except Exception as e:
        print("Error updating README.md:", e)

if __name__ == "__main__":
    while True:
        update_readme()
        time.sleep(300)