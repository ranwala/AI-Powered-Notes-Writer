class MessageDecorator:

    @classmethod
    def decorate_message(cls, message):
        """ Modify LLM generated message """
        sentiment = message['sentiment']
        themes = message['themes']
        actions = message['action_items']
        motivational_message = message['motivational_message']
        score = message['productivity_score']

        lines = [
        "### 1. Overall Sentiment",
        f"**Label:** {sentiment['label']}",
        f"**Reason:** {sentiment['reason']}\n",
        "### 2. Main Themes",
        f"{cls.formated_list(themes)}\n",
        "### 3. Suggested Action Items",
        f"{cls.formated_list(actions)}\n",
        f"### 4. Motivational Message",
        f"{motivational_message}\n",
        "### 4. Productivity Score",
        f"**{score}/10**"
        ]

        return '\n'.join(lines)

    @classmethod
    def formated_list(cls, items):
        """ Format list of items """
        return f"{'\n'.join(f"    *. {item}" for item in items)}"