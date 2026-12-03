"""Guards for API responses, YouTube IDs, graph node dates, and env parsing.

Standalone unittest. Heavy optional deps are stubbed so these leftover
modules can be imported without in-repo installs.
"""

from __future__ import annotations

import datetime as dt
import os
import sys
import types
import unittest
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1]
if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))


class _Stub(types.ModuleType):
    def __getattr__(self, name):
        val = type(name, (), {'__module__': self.__name__})
        setattr(self, name, val)
        return val


def _install_stubs() -> None:
    def ensure(name: str) -> types.ModuleType:
        existing = sys.modules.get(name)
        if isinstance(existing, _Stub):
            return existing
        # Replace empty placeholder modules that lack the attributes importers need.
        if existing is not None and getattr(existing, "__file__", None):
            return existing
        mod = _Stub(name)
        sys.modules[name] = mod
        return mod

    # langchain_core.documents.Document
    lc = ensure("langchain_core")
    docs = ensure("langchain_core.documents")
    cb = ensure("langchain_core.callbacks")

    class Document:
        def __init__(self, page_content="", metadata=None):
            self.page_content = page_content
            self.metadata = metadata or {}

    class BaseCallbackHandler:
        pass

    docs.Document = Document
    cb.BaseCallbackHandler = BaseCallbackHandler

    yta = ensure("youtube_transcript_api")
    proxies = ensure("youtube_transcript_api.proxies")

    class _Transcript(list):
        def to_raw_data(self):
            return list(self)

    class YouTubeTranscriptApi:
        def __init__(self, *a, **k):
            pass

        def fetch(self, *a, **k):
            return _Transcript()

    class GenericProxyConfig:
        def __init__(self, *a, **k):
            pass

    yta.YouTubeTranscriptApi = YouTubeTranscriptApi
    proxies.GenericProxyConfig = GenericProxyConfig

    for name in (
        "transformers",
        "langchain_huggingface",
        "langchain_google_genai",
        "langchain_openai",
        "langchain_neo4j",
        "langchain_community",
        "langchain_community.graphs",
        "langchain_community.graphs.graph_document",
        "langchain_community.embeddings",
        "boto3",
        "fastapi",
        "pydantic",
    ):
        ensure(name)

    neo4j = ensure("neo4j")
    neo4j_exc = ensure("neo4j.exceptions")

    class DateTime:
        pass

    neo4j.time = types.SimpleNamespace(DateTime=DateTime)
    neo4j.GraphDatabase = types.SimpleNamespace(driver=lambda *a, **k: None)
    neo4j_exc.TransientError = type("TransientError", (Exception,), {})

    # Avoid FastAPI/pydantic when loading user_credential via common_fn
    uc = ensure("src.entities.user_credential")

    class Neo4jCredentials:
        pass

    uc.Neo4jCredentials = Neo4jCredentials


_install_stubs()

from src.api_response import create_api_response  # noqa: E402
from src.document_sources.youtube import get_documents_from_youtube  # noqa: E402
from src.graph_query import extract_node_elements, process_node  # noqa: E402
from src.shared.common_fn import get_value_from_env  # noqa: E402
from src.shared.llm_graph_builder_exception import LLMGraphBuilderException  # noqa: E402


class FakeNode:
    def __init__(self, element_id, labels, props):
        self.element_id = element_id
        self.labels = set(labels)
        self._props = props

    def __iter__(self):
        return iter(self._props)

    def get(self, key):
        return self._props[key]


class TestApiResponse(unittest.TestCase):
    def test_failed_count_is_emitted_without_success_count(self) -> None:
        resp = create_api_response("Failed", failed_count=3, message="partial")
        self.assertEqual(resp["status"], "Failed")
        self.assertEqual(resp["failed_count"], 3)
        self.assertNotIn("success_count", resp)


class TestYoutubeId(unittest.TestCase):
    def test_youtu_be_embed_and_shorts_urls_parse(self) -> None:
        cases = {
            "https://youtu.be/dQw4w9WgXcQ": "dQw4w9WgXcQ",
            "https://www.youtube.com/embed/dQw4w9WgXcQ": "dQw4w9WgXcQ",
            "https://www.youtube.com/shorts/dQw4w9WgXcQ": "dQw4w9WgXcQ",
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ": "dQw4w9WgXcQ",
        }
        for url, expected in cases.items():
            with self.subTest(url=url):
                youtube_id, _pages = get_documents_from_youtube(url)
                self.assertEqual(youtube_id, expected)


class TestProcessNodeDates(unittest.TestCase):
    def test_stdlib_datetime_is_isoformat_string(self) -> None:
        created = dt.datetime(2024, 1, 2, 3, 4, 5)
        node = FakeNode("n1", ["Person"], {"created": created, "name": "Ada"})
        out = process_node(node)
        self.assertIsInstance(out["properties"]["created"], str)
        self.assertEqual(out["properties"]["created"], created.isoformat())
        self.assertEqual(out["properties"]["name"], "Ada")


class TestProcessNodeErrors(unittest.TestCase):
    def test_broken_node_is_not_appended_as_none(self) -> None:
        class Boom:
            element_id = "bad"

            @property
            def labels(self):
                raise RuntimeError("no labels")

            def __iter__(self):
                return iter(())

            def get(self, key):
                return None

        records = [{"nodes": [Boom(), FakeNode("ok", ["Doc"], {"title": "x"})]}]
        result = extract_node_elements(records)
        self.assertIsNotNone(result)
        self.assertTrue(all(item is not None for item in result), f"got {result!r}")
        ids = [item["element_id"] for item in result]
        self.assertEqual(ids, ["ok"])


class TestEnvValues(unittest.TestCase):
    def test_whitespace_only_env_falls_back_to_default(self) -> None:
        key = "LGB_GUARD_WHITESPACE_ENV"
        os.environ[key] = "   \t  "
        try:
            value = get_value_from_env(key, 10000, "int")
        finally:
            os.environ.pop(key, None)
        self.assertEqual(value, 10000)


if __name__ == "__main__":
    unittest.main()
