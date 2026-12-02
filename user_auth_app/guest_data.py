"""Template data for the guest account.

Only plain data lives here. ``reset_guest_data`` turns it into database rows.
People are referenced by e-mail.
The key ``GUEST`` stands for the guest account.
"""

GUEST = 'guest'

DEMO_USERS = [
    {'email': 'anna.schmidt@kanmind.demo', 'fullname': 'Anna Schmidt'},
    {'email': 'ben.weber@kanmind.demo', 'fullname': 'Ben Weber'},
    {'email': 'clara.fischer@kanmind.demo', 'fullname': 'Clara Fischer'},
]

BOARDS = [
    {
        'title': 'Website Relaunch',
        'members': [
            'anna.schmidt@kanmind.demo',
            'ben.weber@kanmind.demo',
        ],
        'tasks': [
            {
                'title': 'Review design mockups',
                'description': 'Check the new homepage mockups.',
                'status': 'review',
                'priority': 'high',
                'assignee': 'anna.schmidt@kanmind.demo',
                'reviewer': GUEST,
                'due_in_days': 2,
                'comments': [
                    {'author': 'anna.schmidt@kanmind.demo',
                     'content': 'Mockups are ready for review.'},
                ],
            },
            {
                'title': 'Write homepage copy',
                'description': 'Draft the texts for the start page.',
                'status': 'in-progress',
                'priority': 'medium',
                'assignee': 'ben.weber@kanmind.demo',
                'reviewer': 'anna.schmidt@kanmind.demo',
                'due_in_days': 5,
                'comments': [
                    {'author': GUEST,
                     'content': 'Please keep the tone friendly.'},
                ],
            },
            {
                'title': 'Build contact form',
                'description': 'Name, e-mail and message field.',
                'status': 'to-do',
                'priority': 'medium',
                'assignee': GUEST,
                'reviewer': 'ben.weber@kanmind.demo',
                'due_in_days': 10,
                'comments': [],
            },
            {
                'title': 'Move domain',
                'description': 'Switch the domain to the new hosting.',
                'status': 'done',
                'priority': 'low',
                'assignee': 'ben.weber@kanmind.demo',
                'reviewer': None,
                'due_in_days': -3,
                'comments': [],
            },
        ],
    },
    {
        'title': 'Marketing Q1',
        'members': [
            'clara.fischer@kanmind.demo',
            'anna.schmidt@kanmind.demo',
        ],
        'tasks': [
            {
                'title': 'Plan newsletter',
                'description': 'Topics and send dates for January.',
                'status': 'to-do',
                'priority': 'high',
                'assignee': 'clara.fischer@kanmind.demo',
                'reviewer': GUEST,
                'due_in_days': 3,
                'comments': [
                    {'author': 'clara.fischer@kanmind.demo',
                     'content': 'First draft of the topics is in.'},
                ],
            },
            {
                'title': 'Social media calendar',
                'description': 'Posts for the next four weeks.',
                'status': 'in-progress',
                'priority': 'low',
                'assignee': GUEST,
                'reviewer': 'clara.fischer@kanmind.demo',
                'due_in_days': 14,
                'comments': [],
            },
        ],
    },
]