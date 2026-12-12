"""Select the upstream README sections displayed in the getting started guide."""
import re


def getting_started(markdown):
    sections = {}
    section = None
    fence = None
    for line in markdown.splitlines(keepends=True):
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
        elif marker:
            fence = marker[1]
        elif line.startswith('## '):
            section = line[3:].strip()
            sections[section] = []
        if section is not None:
            sections[section].append(line)

    return ''.join(sections['Requirements'] + sections['Quick start'])
