class QueryEngine:
    def __init__(self, config):
        self.config = config

    def ask(self, question: str):
        """
        Orchestrates:
        1. classify question
        2. retrieve lexical results
        3. retrieve vector results
        4. merge and rank
        5. build grounded prompt
        6. call generator
        7. format answer
        """
        raise NotImplementedError