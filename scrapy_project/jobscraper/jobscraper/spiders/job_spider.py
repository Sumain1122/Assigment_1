import scrapy
import csv


class JobSpider(scrapy.Spider):
    name = "job_spider"

    def start_requests(self):
        with open("../../data/raw/job_links.csv", "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            for row in reader:
                yield scrapy.Request(url=row["job_url"], callback=self.parse)

    def parse(self, response):

        # ✅ WORKING SELECTORS
        title = response.css("h1::text").get()
        company = response.css("h2::text").get()
        location = response.css(".subtitle::text").getall()

        location = location[1] if len(location) > 1 else ""

        description = response.css("div.content p::text").getall()
        description = " ".join(description).strip()

        yield {
            "title": title,
            "company": company,
            "location": location,
            "description": description,
            "job_url": response.url
        }