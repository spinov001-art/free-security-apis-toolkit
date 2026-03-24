"""Free Security APIs Toolkit — 5 security APIs in one script."""
import requests
import hashlib
from datetime import datetime

def check_password_breach(password):
    """Check if password was in a data breach (HIBP, free, no key)."""
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    resp = requests.get(f'https://api.pwnedpasswords.com/range/{sha1[:5]}')
    for line in resp.text.splitlines():
        h, count = line.split(':')
        if h == sha1[5:]:
            return {'pwned': True, 'count': int(count)}
    return {'pwned': False, 'count': 0}

def check_domain_age(domain):
    """Check domain registration date (RDAP, free, no key)."""
    try:
        resp = requests.get(f'https://rdap.org/domain/{domain}', timeout=10).json()
        for event in resp.get('events', []):
            if event['eventAction'] == 'registration':
                reg = event['eventDate'][:10]
                days = (datetime.now() - datetime.strptime(reg, '%Y-%m-%d')).days
                return {'domain': domain, 'registered': reg, 'age_days': days}
    except:
        pass
    return {'domain': domain, 'registered': 'Unknown'}

def check_pypi_package(name):
    """Check PyPI package for supply chain risks (free, no key)."""
    resp = requests.get(f'https://pypi.org/pypi/{name}/json')
    if resp.status_code != 200:
        return {'package': name, 'risk': 'HIGH', 'reason': 'Not found'}
    info = resp.json()['info']
    risks = []
    if not info.get('home_page') and not info.get('project_urls'):
        risks.append('No repo link')
    if not info.get('author') or info['author'] == 'UNKNOWN':
        risks.append('No author')
    releases = resp.json()['releases']
    if len(releases) < 3:
        risks.append(f'Only {len(releases)} releases')
    risk = 'LOW' if not risks else 'MEDIUM' if len(risks) <= 2 else 'HIGH'
    return {'package': name, 'risk': risk, 'signals': risks}

if __name__ == '__main__':
    print("=== Free Security APIs Toolkit ===\n")
    
    print("1. Password Breach Check (HIBP):")
    for pwd in ['password123', 'xK9#mL2&pQ']:
        r = check_password_breach(pwd)
        status = f'PWNED {r["count"]:,}x' if r['pwned'] else 'Safe'
        print(f"   {pwd}: {status}")
    
    print("\n2. Domain Age Check (RDAP):")
    for d in ['google.com', 'github.com']:
        r = check_domain_age(d)
        print(f"   {d}: registered {r.get('registered','?')}, {r.get('age_days','?')} days old")
    
    print("\n3. PyPI Supply Chain Check:")
    for pkg in ['requests', 'flask']:
        r = check_pypi_package(pkg)
        print(f"   {pkg}: {r['risk']} {', '.join(r.get('signals',[]))}")
