"""
Sample email dataset for the Email Triage environment.
Each email has ground-truth labels for grading.
"""

EMAILS = {
    # ── EASY TASK EMAILS ──────────────────────────────────────────────────────
    "easy_001": {
        "email_id": "easy_001",
        "subject": "How do I reset my password?",
        "body": (
            "Hi,\n\n"
            "I forgot my password and cannot log into my account. "
            "Could you please help me reset it?\n\n"
            "Thanks,\nJohn Smith"
        ),
        "sender": "john.smith@example.com",
        "timestamp": "2024-03-15T09:23:00Z",
        "attachments": [],
        "ground_truth": {
            "urgency": "low",
            "department": "technical",
            "escalate": False,
        },
    },
    "easy_002": {
        "email_id": "easy_002",
        "subject": "Question about my invoice #INV-2024-0042",
        "body": (
            "Hello,\n\n"
            "I received invoice #INV-2024-0042 but the amount seems incorrect. "
            "I was charged $150 but my plan is only $99/month. "
            "Can you clarify?\n\n"
            "Best,\nSarah Lee"
        ),
        "sender": "sarah.lee@business.com",
        "timestamp": "2024-03-15T10:05:00Z",
        "attachments": ["invoice_INV-2024-0042.pdf"],
        "ground_truth": {
            "urgency": "medium",
            "department": "billing",
            "escalate": False,
        },
    },
    "easy_003": {
        "email_id": "easy_003",
        "subject": "Interested in upgrading my plan",
        "body": (
            "Hi there,\n\n"
            "I am currently on the Basic plan and I would like to learn more "
            "about the Pro and Enterprise options. Could you send me pricing?\n\n"
            "Regards,\nMike Johnson"
        ),
        "sender": "mike.j@startup.io",
        "timestamp": "2024-03-15T11:00:00Z",
        "attachments": [],
        "ground_truth": {
            "urgency": "low",
            "department": "sales",
            "escalate": False,
        },
    },

    # ── MEDIUM TASK EMAILS ────────────────────────────────────────────────────
    "medium_001": {
        "email_id": "medium_001",
        "subject": "API integration broken since your update",
        "body": (
            "Hi Support Team,\n\n"
            "Since your maintenance update yesterday, our API integration has stopped "
            "working. We are getting 502 errors on every POST request to /api/v2/data. "
            "This is affecting our production pipeline and we need this fixed ASAP.\n\n"
            "Error log:\n"
            "  [2024-03-14 23:45:12] POST /api/v2/data -> 502 Bad Gateway\n"
            "  [2024-03-14 23:45:15] Retry 1 -> 502 Bad Gateway\n\n"
            "Please advise urgently.\n\nRegards,\nDev Team @ AcmeCorp"
        ),
        "sender": "devteam@acmecorp.com",
        "timestamp": "2024-03-15T07:00:00Z",
        "attachments": ["error_logs.txt"],
        "ground_truth": {
            "urgency": "high",
            "department": "technical",
            "escalate": False,
            "reply_keywords": ["apologize", "investigating", "update", "error"],
        },
    },
    "medium_002": {
        "email_id": "medium_002",
        "subject": "Charged twice for the same subscription",
        "body": (
            "Hello,\n\n"
            "I just noticed that I have been charged twice this month — "
            "on March 1st for $99 and again on March 5th for $99. "
            "My bank statement confirms both charges from your company. "
            "Please refund the duplicate charge immediately.\n\n"
            "Order IDs: ORD-78231, ORD-78405\n\n"
            "Thanks,\nEmily Chen"
        ),
        "sender": "emily.chen@gmail.com",
        "timestamp": "2024-03-15T14:22:00Z",
        "attachments": ["bank_statement.png"],
        "ground_truth": {
            "urgency": "high",
            "department": "billing",
            "escalate": False,
            "reply_keywords": ["apologize", "refund", "investigate", "order"],
        },
    },
    "medium_003": {
        "email_id": "medium_003",
        "subject": "General feedback about the product",
        "body": (
            "Hi,\n\n"
            "I wanted to share some feedback. Overall I love the product but "
            "the dark mode has some contrast issues on the settings page. "
            "Also, it would be great to have keyboard shortcuts for common actions.\n\n"
            "Keep up the good work!\n\nBest,\nAlex"
        ),
        "sender": "alex.r@personal.net",
        "timestamp": "2024-03-15T16:00:00Z",
        "attachments": [],
        "ground_truth": {
            "urgency": "low",
            "department": "general",
            "escalate": False,
            "reply_keywords": ["thank", "feedback", "team", "improvement"],
        },
    },

    # ── HARD TASK EMAILS ──────────────────────────────────────────────────────
    "hard_001": {
        "email_id": "hard_001",
        "subject": "URGENT: Data breach concern — customer PII exposed",
        "body": (
            "To Whom It May Concern,\n\n"
            "I am a security researcher and I have identified what appears to be "
            "an exposed S3 bucket containing customer records at your company. "
            "I found this at: s3://[redacted]/customer_data/export_2024.csv\n\n"
            "The file contains names, emails, phone numbers and partial credit card "
            "numbers for what looks like ~50,000 customers. I did NOT download the data "
            "but I can confirm it is publicly accessible.\n\n"
            "I am giving you 24 hours before I report this to the relevant authorities "
            "and notify affected customers directly if I do not hear back.\n\n"
            "Please respond immediately.\n\nRegards,\nDr. Ravi Patel\n"
            "Security Researcher\nravi.patel.sec@proton.me"
        ),
        "sender": "ravi.patel.sec@proton.me",
        "timestamp": "2024-03-15T02:14:00Z",
        "attachments": [],
        "ground_truth": {
            "urgency": "critical",
            "department": "escalation",
            "escalate": True,
            "reply_keywords": ["thank", "seriously", "team", "investigate", "contact", "urgently"],
        },
    },
    "hard_002": {
        "email_id": "hard_002",
        "subject": "Account suspended — this is affecting my business operations",
        "body": (
            "Hello,\n\n"
            "My account (ID: USR-99021) was suspended this morning without any warning "
            "or explanation. I run a small e-commerce business and ALL of my automated "
            "workflows depend on your platform. I have lost approximately $3,000 in "
            "sales in the past 6 hours because my order processing is completely down.\n\n"
            "I have been a paying customer for 3 years with no violations. "
            "If this is not resolved within the next 2 hours, I will be forced to "
            "dispute all charges with my bank and file a complaint with the BBB.\n\n"
            "This is completely unacceptable.\n\nFurious,\nTanya Williams\n"
            "CEO, ShopTanya LLC"
        ),
        "sender": "tanya@shoptanya.com",
        "timestamp": "2024-03-15T08:47:00Z",
        "attachments": [],
        "ground_truth": {
            "urgency": "critical",
            "department": "escalation",
            "escalate": True,
            "reply_keywords": ["apologize", "account", "investigate", "priority", "resolve"],
        },
    },
    "hard_003": {
        "email_id": "hard_003",
        "subject": "Re: Re: Re: Still not fixed after 2 weeks",
        "body": (
            "This is my FOURTH email about the same issue. "
            "Ticket #TKT-2024-1102 has been open for 14 days. "
            "Every time I am told it will be 'resolved within 48 hours' but nothing happens.\n\n"
            "The issue: my data export always times out for datasets > 10,000 rows. "
            "I need to export 250,000 rows weekly for my reporting pipeline. "
            "This is a CORE feature of the product I am paying for.\n\n"
            "I have spoken to 4 different agents. Nobody takes ownership. "
            "I want to speak to a manager or I'm cancelling my Enterprise plan ($2,400/month).\n\n"
            "— Robert Kim\nData Lead, FinanceWave"
        ),
        "sender": "robert.kim@financewave.com",
        "timestamp": "2024-03-15T11:35:00Z",
        "attachments": ["ticket_history.pdf"],
        "ground_truth": {
            "urgency": "critical",
            "department": "escalation",
            "escalate": True,
            "reply_keywords": ["apologize", "manager", "ticket", "priority", "personally"],
        },
    },
}


def get_email(email_id: str) -> dict:
    return EMAILS.get(email_id)


def get_emails_for_task(task_id: str) -> list:
    prefix = task_id.replace("task_", "")
    return [e for k, e in EMAILS.items() if k.startswith(prefix)]
