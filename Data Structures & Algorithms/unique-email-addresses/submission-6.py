class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        seen = {}
        for email in emails:
            local, domain = email.split("@")
            local = email.split("+")[0].replace(".","")
            seen.add(local + "@" + domain)
            return len(seen)

        
        