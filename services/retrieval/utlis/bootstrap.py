from pathlib import Path
from services.retrieval.embeddings.embeddings import EmbeddingStore
from services.retrieval.repository.course_repository import CourseRepository
from services.retrieval.retriever.retriever import Retriever
from services.retrieval.filters.filters import (
    FilterRegistry,
    NextIntakeFilter,
    CourseLevelFilter,
    FreeEducationFilter,
    WithoutIELTSFilter,
    FullyFundedFilter,
    UniversityNameFilter,
)

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "data" / "filtered_df.csv"

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
EMBEDDINGS_DIR = f"{BASE_DIR}/data/embeddings"


def create_retriever() -> Retriever:
    print(CSV_PATH)
    repo = CourseRepository(CSV_PATH)

    docs = repo.build_documents()

    store = EmbeddingStore(EMBEDDING_MODEL_NAME, EMBEDDINGS_DIR)
    _, index, stored_docs = store.load_or_create(docs)

    filter_registry = FilterRegistry([
        NextIntakeFilter(),
        CourseLevelFilter(),
        FreeEducationFilter(),
        WithoutIELTSFilter(),
        FullyFundedFilter(),
        UniversityNameFilter(),
    ])

    return Retriever(
        index=index,
        embedding_model=store.model,
        documents=stored_docs,
        repo=repo,
        filter_registry=filter_registry
    )
