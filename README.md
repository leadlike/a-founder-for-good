# Lead Like a Founder — For Good

> Build like a founder, spend like a student.
> Servers, AI, databases, hosting and domains that cost nothing, some of them for good.
> One rule: **only pay for what you can't build yourself.**

**Last checked: December 2026.** Free tiers change often, and without notice.
Every line links to its source. Anything that could not be confirmed is marked ⚠️ *verify*.
Always check the official page before relying on an offer.

---

## Contents

1. [Cloud credits at sign-up](#1-cloud-credits-at-sign-up)
2. [Servers that stay free](#2-servers-that-stay-free)
3. [Web hosting and code](#3-web-hosting-and-code)
4. [Databases](#4-databases)
5. [Artificial intelligence](#5-artificial-intelligence)
6. [Free domains and subdomains](#6-free-domains-and-subdomains)
7. [Startup programs (big credits)](#7-startup-programs-big-credits)
8. [Golden rules: never get a surprise bill](#8-golden-rules-never-get-a-surprise-bill)

---

## 1. Cloud credits at sign-up

| Provider | What you get | Duration | Source |
|---|---|---|---|
| **AWS** | **$100** when you open the account, plus **up to $100 more** for completing 5 short missions ($20 each) | Missions must be done within 6 months. The Free plan ends after 6 months or when credits run out | [AWS Blog](https://aws.amazon.com/blogs/aws/aws-free-tier-update-new-customers-can-get-started-and-explore-aws-with-up-to-200-in-credits), [AWS Docs](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier-plans-activities.html) |
| **Google Cloud** | **$300** in credit, plus 20+ products free within monthly limits | 90 days for the credit | [Google Cloud Free](https://docs.cloud.google.com/free) |
| **Azure** | **$200** in credit, plus some services free for 12 months | 30 days for the credit | ⚠️ *verify* on the official Azure page |

### The 5 AWS missions ($20 each)

It's like getting paid to go back to school:
- launch a server (EC2);
- create a database (RDS);
- write a small function (Lambda);
- ask AWS's AI a question (Bedrock);
- set up a budget alert (AWS Budgets).

You'll find them in the "Explore AWS" widget of the console.

⚠️ Joining an *AWS Organization* or enabling *Control Tower* **makes you lose** the missions ([source](https://builder.aws.com/content/3LGSic88DMEvgRawivmcgJH1rDL/how-to-get-dollar100-in-free-aws-credits-plus-dollar100-more-a-step-by-step-guide)).

---

## 2. Servers that stay free

| Provider | What you get | Watch out for | Source |
|---|---|---|---|
| **Oracle Cloud – Always Free** | ARM servers (Ampere A1): **about 2 CPUs and 12 GB of RAM, running 24/7** (1,500 OCPU-hours and 9,000 GB-hours per month), plus 2 small AMD VMs | Cut in half in 2026 (was 4 CPUs and 24 GB). **Idle servers may be reclaimed by Oracle** (CPU under 20% over 7 days). Your home region can't be changed after sign-up. "Out of capacity" errors are common in some regions | [Oracle Docs](https://docs.oracle.com/en-us/iaas/Content/FreeTier/resourceref.htm), [Linuxiac](https://linuxiac.com/?p=214114) |
| **Google Cloud – Free Tier** | One small `e2-micro` VM | Only in some US regions ⚠️ *verify* | [Google Cloud Free](https://docs.cloud.google.com/free) |

💡 **Good to know:** Oracle has a region in **Jerusalem** (Israel Central) and one in **Frankfurt**, a good choice from Europe or Israel.
Only one free account is allowed per person: don't try to open a second one.

---

## 3. Web hosting and code

| Service | Free | Source |
|---|---|---|
| **Cloudflare Workers** | About **100,000 requests per day**. Resets daily at midnight UTC, and blocks rather than bills when you hit the limit | [Workers limits](https://developers.cloudflare.com/workers/platform/limits), [Pricing](https://developers.cloudflare.com/workers/platform/pricing/) |
| **Cloudflare Pages** | Static sites (up to 20,000 files per site, 25 MB max per file) | [Pages limits](https://developers.cloudflare.com/pages/platform/limits/) |
| **Cloudflare R2** | File storage with a free allowance ⚠️ *verify exact quota* | [Cloudflare Plans](https://www.cloudflare.com/plans/) |
| **Cloudflare** (other) | DNS, SSL certificates, tunnels (expose a server without opening ports), email routing | [Cloudflare Plans](https://www.cloudflare.com/plans/) |
| **GitHub** | Unlimited repos, **GitHub Pages**, **GitHub Actions** (CI), **Codespaces** (a dev machine in the cloud) ⚠️ *verify hour quotas* | [GitHub Pricing](https://github.com/pricing) |
| **Vercel (Hobby)** | Front-end hosting. **Personal use only**: commercial use needs the Pro plan ⚠️ *verify quotas* | [Vercel Pricing](https://vercel.com/pricing) |

---

## 4. Databases

| Service | Free | Watch out for | Source |
|---|---|---|---|
| **Supabase** | 500 MB Postgres, 1 GB file storage, 5 GB bandwidth, 50,000 monthly active users, 2 projects | **Projects pause after 1 week of inactivity** | [2026 guide](https://dev.to/mahdi_benrhouma_fe1c6005/supabase-free-tier-limits-in-2026-what-you-actually-get-and-when-you-will-hit-them-4mhe), [Neon vs Supabase](https://neon.com/guides/neon-vs-supabase-free-plan) |
| **Neon** | Serverless Postgres, up to 100 projects that scale to zero, about 1 GB of storage | Compute sleeps when unused, so the first request is a bit slower | [Neon vs Supabase](https://neon.com/guides/neon-vs-supabase-free-plan) |
| **Cloudflare D1** | Managed SQLite on the free plan (about 5M rows read/day, 100K written/day, 5 GB) ⚠️ *verify numbers* | Tied to Cloudflare Workers | [D1 Docs](https://developers.cloudflare.com/d1/) |

---

## 5. Artificial intelligence

### Gemini API (Google): a limited free tier

- Google offers a **free tier on the Gemini API**, with per-minute and per-day limits.
- **Limits are no longer published as a fixed table**: check them in [Google AI Studio → Rate limits](https://aistudio.google.com/rate-limit) ([official docs](https://ai.google.dev/gemini-api/docs/rate-limits)).
- **Each model has its own limit.** The trick: start with the best model and, when it hits its cap, switch to the next one automatically. Same work, many more free requests per day.

👉 Ready-to-use script: [`scripts/gemini_fallback.py`](scripts/gemini_fallback.py)

⚠️ Creating several API keys does not multiply your limits ([source](https://www.activepieces.com/blog/gemini-api-rate-limits-for-every-tier-in-2026.md)). Follow Google's terms of use.
⚠️ Models change and get retired: check the current model names in AI Studio.

### Other AI options

- **AWS Bedrock**: one of the 5 AWS missions ($20 credit) is precisely to try Bedrock.
- **Google Cloud**: the $300 credit also covers Vertex AI.

---

## 6. Free domains and subdomains

You'll still pay for your main `.com` (about $10–15 a year), but for side projects and prototypes:

| Option | Example | Source |
|---|---|---|
| **GitHub Pages** | `myproject.github.io` | [GitHub Pages](https://pages.github.com/) |
| **Cloudflare Pages** | `myproject.pages.dev` | [Cloudflare Pages](https://pages.cloudflare.com/) |
| **Cloudflare Workers** | `myproject.myname.workers.dev` | [Workers](https://workers.cloudflare.com/) |
| **eu.org** | `myproject.eu.org`. A real free domain, run by volunteers since **1996**. Approval is manual, so be patient | [nic.eu.org](https://nic.eu.org/) |

---

## 7. Startup programs (big credits)

You need a company and, for the larger amounts, often an investor or a partner accelerator.

| Program | Amounts | Source |
|---|---|---|
| **AWS Activate** | $1,000 (Founders tier, no investor needed), up to $100,000+ through a partner | [AWS Activate](https://aws.amazon.com/aws-startups/learn/everything-you-need-to-know-about-aws-activate-credits/) |
| **Google for Startups Cloud Program** | From a few thousand dollars up to $200,000, or $350,000 for AI startups ⚠️ *verify* | [2026 comparison](https://guptadeepak.com/aws-activate-vs-microsoft-for-startups-vs-google-for-startups/) |
| **Microsoft for Startups** | $1,000–$5,000 open to everyone, up to $150,000 through the investor network ⚠️ *verify* | [2026 comparison](https://guptadeepak.com/aws-activate-vs-microsoft-for-startups-vs-google-for-startups/) |

A larger community list: [awesome-startup-credits](https://github.com/avinash201199/awesome-startup-credits).

---

## 8. Golden rules: never get a surprise bill

1. **Stay on the free plan.** Never click "Upgrade" or "Pay As You Go" by accident. On Oracle and on AWS (Free plan), you are not charged until you make that upgrade.
2. **Create a $1 budget alert** on day one. It warns you, but **it does not stop** spending.
3. **Only create resources labeled "Always Free" or "Free Tier eligible".** If a price shows up, cancel.
4. **One free account per person.** Duplicate accounts are forbidden and can be closed.
5. **Virtual and prepaid cards are often refused** at sign-up (Oracle refuses them). Use a real Visa or Mastercard. It's used for verification, with a temporary hold.
6. **Secure your servers from day one.** A hacked server can get expensive: firewall, fail2ban, strong passwords, no unnecessary open ports.
7. **Write down your end dates** (30 days, 90 days, 6 months) in your calendar.

---

## Contributing

Found an offer that changed, or a deal we missed? Open an *issue* or a *pull request* with **the official source**.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): free to share and adapt, with attribution.
