class IndexBuilder:
    def __init__(self, config):
        self.config = config

    def run(self) -> None:
        """
        Orchestrates:
        1. load chunks
        2. build lexical index
        3. build embeddings
        4. build vector index
        5. persist artifacts
        """
        raise NotImplementedError