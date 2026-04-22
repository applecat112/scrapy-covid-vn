# BoYTe COVID-19 Spider

## Overview
This project uses Scrapy to crawl COVID-19 timeline data from Vietnam’s Ministry of Health (via Web Archive).

It extracts:
- Date/time of report  
- Number of new cases  
- Cases by city/province  

---

## Requirements
- Python 3.x  
- Scrapy  

Install dependencies:
```bash
pip install scrapy
```

## How to run
```bash
scrapy crawl bo_y_te -o data.json
```

## Output Format
```json
{
  "time": "07/09/2021",
  "new_case": "12000",
  "city_case": [
    {"city": "TP HCM", "case": 8000},
    {"city": "Ha Noi", "case": 300}
  ]
}
```
## How It Works
- Uses XPath to extract timeline data
- Removes Vietnamese accents for easier text processing
- Applies regex to parse case numbers
- Follows pagination links automatically

## Note 
Data is collected from Web Archive, so the original site may change over time; parsing depends on the page structure, and some fields may be missing.
