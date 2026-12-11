def build_jira_description(ticket):

    content = []

    # Problem Heading
    content.append({
        "type": "heading",
        "attrs": {
            "level": 2
        },
        "content": [
            {
                "type": "text",
                "text": "Problem"
            }
        ]
    })

    # Problem Paragraph
    content.append({
        "type": "paragraph",
        "content": [
            {
                "type": "text",
                "text": ticket["problem"]
            }
        ]
    })

    # Steps Heading
    content.append({
        "type": "heading",
        "attrs": {
            "level": 2
        },
        "content": [
            {
                "type": "text",
                "text": "Steps to Reproduce"
            }
        ]
    })

    # Steps List
    for step in ticket["steps_to_reproduce"]:
        content.append({
            "type": "bulletList",
            "content": [
                {
                    "type": "listItem",
                    "content": [
                        {
                            "type": "paragraph",
                            "content": [
                                {
                                    "type": "text",
                                    "text": step
                                }
                            ]
                        }
                    ]
                }
            ]
        })

    # Expected Result
    content.append({
        "type": "heading",
        "attrs": {
            "level": 2
        },
        "content": [
            {
                "type": "text",
                "text": "Expected Result"
            }
        ]
    })

    content.append({
        "type": "paragraph",
        "content": [
            {
                "type": "text",
                "text": ticket["expected_result"]
            }
        ]
    })

    # Actual Result
    content.append({
        "type": "heading",
        "attrs": {
            "level": 2
        },
        "content": [
            {
                "type": "text",
                "text": "Actual Result"
            }
        ]
    })

    content.append({
        "type": "paragraph",
        "content": [
            {
                "type": "text",
                "text": ticket["actual_result"]
            }
        ]
    })

    # Business Impact
    content.append({
        "type": "heading",
        "attrs": {
            "level": 2
        },
        "content": [
            {
                "type": "text",
                "text": "Business Impact"
            }
        ]
    })

    content.append({
        "type": "paragraph",
        "content": [
            {
                "type": "text",
                "text": ticket["business_impact"]
            }
        ]
    })

    return {
        "type": "doc",
        "version": 1,
        "content": content
    }