import requests
import yaml
from datetime import datetime

def fetch_jobs(description="python", location="seoul", limit=5):
    url = "https://jobs.github.com/positions.json"
    params = {"description": description, "location": location}
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        jobs = response.json()
        if not jobs:
            print("No jobs found.")
            return None

        jobs = jobs[:limit]
        data = {
            "fetched_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "jobs": []
        }

        for job in jobs:
            job_info = {
                "id": job.get("id"),
                "type": job.get("type"),
                "url": job.get("url"),
                "created_at": job.get("created_at"),
                "company": job.get("company"),
                "title": job.get("title"),
                "location": job.get("location"),
                "description": job.get("description"),
                "how_to_apply": job.get("how_to_apply")
            }
            data["jobs"].append(job_info)

        with open("jobs.yml", "w", encoding="utf-8") as f:
            yaml.dump(data, f, allow_unicode=True)

        print(f"[{data['fetched_at']}] {len(jobs)} jobs saved to jobs.yml")

    except Exception as e:
        print(f"Error fetching jobs: {e}")

def update_readme(data):
    try:
        # 기존 README 내용 읽기
        with open("README.md", "r", encoding="utf-8") as f:
            readme_lines = f.readlines()

        # 📌 자동 생성 부분 시작 위치 찾기
        marker = "## 📌 최신 일자리 목록 (자동 업데이트)\n"
        if marker in readme_lines:
            index = readme_lines.index(marker)
            readme_lines = readme_lines[:index]
        else:
            readme_lines.append("\n")

        # 새 목록 만들기
        readme_lines.append(marker)
        readme_lines.append(f"_업데이트 시각: {data['fetched_at']}_\n\n")
        for i, job in enumerate(data["jobs"], 1):
            readme_lines.append(f"{i}. **{job['title']}** at **{job['company']}**\n")
            readme_lines.append(f"   📍 {job['location']} | 🔗 [지원하기]({job['url']})\n\n")

        # 저장
        with open("README.md", "w", encoding="utf-8") as f:
            f.writelines(readme_lines)

        print("README.md updated successfully.")

    except Exception as e:
        print(f"Error updating README.md: {e}")

if __name__ == "__main__":
    fetch_jobs()  # 한 번만 실행해서 갱신