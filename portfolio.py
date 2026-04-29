import os
import json
import boto3
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

s3 = boto3.client('s3', region_name=os.getenv('AWS_REGION'))
BUCKET_NAME = os.getenv('BUCKET_NAME')

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Aishat Olatunji — AWS Solutions Architect</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, sans-serif; background: #0a0a0a; color: #fff; }
        .hero { padding: 80px 40px; max-width: 800px; margin: 0 auto; }
        h1 { font-size: 48px; font-weight: 700; margin-bottom: 16px; }
        .title { color: #888; font-size: 20px; margin-bottom: 24px; }
        .badge { display: inline-block; background: #1a1a1a; border: 1px solid #333; padding: 6px 14px; border-radius: 20px; font-size: 13px; margin-right: 8px; margin-bottom: 8px; }
        .section { padding: 40px; max-width: 800px; margin: 0 auto; }
        h2 { font-size: 28px; margin-bottom: 24px; color: #fff; }
        .project { background: #111; border: 1px solid #222; border-radius: 12px; padding: 20px; margin-bottom: 16px; }
        .project h3 { font-size: 18px; margin-bottom: 8px; }
        .project p { color: #888; font-size: 14px; line-height: 1.6; }
        .tag { display: inline-block; background: #1a1a1a; color: #888; padding: 3px 8px; border-radius: 4px; font-size: 11px; margin-right: 4px; margin-top: 8px; }
        .links { margin-top: 16px; }
        a { color: #4f9cf9; text-decoration: none; margin-right: 16px; }
        .stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin-top: 24px; }
        .stat { background: #111; border: 1px solid #222; border-radius: 12px; padding: 20px; text-align: center; }
        .stat-number { font-size: 36px; font-weight: 700; color: #4f9cf9; }
        .stat-label { color: #888; font-size: 13px; margin-top: 4px; }
    </style>
</head>
<body>
    <div class="hero">
        <h1>Aishat Olatunji</h1>
        <p class="title">AWS Solutions Architect Professional</p>
        <span class="badge">AWS SA Professional</span>
        <span class="badge">MS Computer Science</span>
        <span class="badge">30 Projects in 30 Days</span>
        <div class="stats">
            <div class="stat">
                <div class="stat-number">30</div>
                <div class="stat-label">Cloud Projects</div>
            </div>
            <div class="stat">
                <div class="stat-number">1</div>
                <div class="stat-label">AWS Pro Cert</div>
            </div>
            <div class="stat">
                <div class="stat-number">6</div>
                <div class="stat-label">WAF Pillars Covered</div>
            </div>
        </div>
    </div>
    <div class="section">
        <h2>Featured Projects</h2>
        <div class="project">
            <h3>AI Morning BOT</h3>
            <p>Replaced 5 apps with one 6am email. Pulls weather, calendar and news then synthesizes with Claude AI.</p>
            <span class="tag">Claude API</span>
            <span class="tag">Lambda</span>
            <span class="tag">EventBridge</span>
            <span class="tag">SES</span>
            <div class="links">
                <a href="https://github.com/AishatAnalytics/ai-morning-bot">GitHub</a>
            </div>
        </div>
        <div class="project">
            <h3>Multi-Region Failover Lab</h3>
            <p>Simulated AWS regional failure. Automatic failover to secondary region in under 10 seconds. Zero data loss.</p>
            <span class="tag">RDS</span>
            <span class="tag">Route53</span>
            <span class="tag">CloudWatch</span>
            <div class="links">
                <a href="https://github.com/AishatAnalytics/multi-region-failover">GitHub</a>
            </div>
        </div>
        <div class="project">
            <h3>IAM Permission Trimmer</h3>
            <p>Scans AWS account for over-permissioned roles and uses Claude AI to recommend least-privilege replacements.</p>
            <span class="tag">IAM</span>
            <span class="tag">Claude API</span>
            <span class="tag">Security</span>
            <div class="links">
                <a href="https://github.com/AishatAnalytics/iam-permission-trimmer">GitHub</a>
            </div>
        </div>
    </div>
    <div class="section">
        <h2>Contact</h2>
        <div class="links">
            <a href="https://www.linkedin.com/in/aishatolatunji/">LinkedIn</a>
            <a href="https://github.com/AishatAnalytics">GitHub</a>
            <a href="mailto:writewithaisha@gmail.com">Email</a>
        </div>
    </div>
</body>
</html>"""

def create_bucket():
    print(f"Creating S3 bucket: {BUCKET_NAME}...")
    try:
        s3.create_bucket(Bucket=BUCKET_NAME)
        print("Bucket created")
    except Exception as e:
        if 'BucketAlreadyOwnedByYou' in str(e):
            print("Bucket already exists")
        else:
            print(f"Bucket error: {e}")

def enable_website_hosting():
    print("Enabling static website hosting...")
    s3.put_bucket_website(
        Bucket=BUCKET_NAME,
        WebsiteConfiguration={
            'IndexDocument': {'Suffix': 'index.html'},
            'ErrorDocument': {'Key': 'error.html'}
        }
    )
    print("Website hosting enabled")

def upload_portfolio():
    print("Uploading portfolio...")
    s3.put_object(
        Bucket=BUCKET_NAME,
        Key='index.html',
        Body=HTML_CONTENT.encode('utf-8'),
        ContentType='text/html'
    )
    print("Portfolio uploaded")

def run():
    print("Serverless Portfolio Site")
    print("=========================\n")

    print("Step 1: Creating S3 bucket...")
    create_bucket()

    print("\nStep 2: Enabling website hosting...")
    enable_website_hosting()

    print("\nStep 3: Uploading portfolio...")
    upload_portfolio()

    website_url = f"http://{BUCKET_NAME}.s3-website-{os.getenv('AWS_REGION')}.amazonaws.com"

    print(f"\nPortfolio live at:")
    print(f"{website_url}")

    report = {
        'timestamp': datetime.now().isoformat(),
        'bucket': BUCKET_NAME,
        'website_url': website_url
    }

    with open('portfolio_report.json', 'w') as f:
        json.dump(report, f, indent=2)

    print("\nReport saved to portfolio_report.json")
    print("\nServerless Portfolio Site complete!")

if __name__ == "__main__":
    run()