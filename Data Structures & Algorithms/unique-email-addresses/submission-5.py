class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        seen = {}
        local, domain = emails.split("@")
        local = emails.split("+")[0].replace(".","")
        seen.add(local + "@" + domain)
        return len(seen)
        