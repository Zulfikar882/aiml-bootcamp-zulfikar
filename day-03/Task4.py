import re
from collections import Counter

text = '''
asha.sharma@codetrade.io wrote to ravi_k99@gmail.com
meera.p+work@company.co.in, phone 022-2555-1234
dev@sub.domain.example.org and +91 98765 43210
not.an.email@ nor @nothing.com -- watch these
'''

# TODO 1: Saare 4 real emails nikalo (last line ke 2 traps skip hone chahiye!)
emails = re.findall(r"[a-z0-9._+-]+@[a-z0-9.-]+\.[a-z]{2,}", text)
print("Emails:", emails)

# TODO 2: Dono Indian phone numbers nikalo (022-2555-1234 aur +91 98765 43210)
phones = re.findall(r"\d{3}-\d{4}-\d{4}|\+91 \d{5} \d{5}", text)
print("Phones:", phones)

# TODO 3: Brackets (...) se har email ko (username, domain) mein split karo
split_emails = re.findall(r"([a-z0-9._+-]+)@([a-z0-9.-]+\.[a-z]{2,})", text)
print("Split:", split_emails)

# TODO 4: Counter se gino har domain par kitne emails hain
domain_counts = Counter(emails for user, emails in split_emails)
print("Domains:", domain_counts)

# TODO 5 (Comments):
# - r"" kyun lagate hain?
# - findall, search, match mein kya difference hai?
# - Email validation sirf regex se kyun nahi karni chahiye?



def test_branch():
    pass