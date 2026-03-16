from __future__ import annotations

from pymilvus import (
    Collection,
    CollectionSchema,
    DataType,
    FieldSchema,
    connections,
    utility,
)

from app.core.config import settings


class MilvusVectorStore:
    def is_enabled(self) -> bool:
        return bool(settings.milvus_host)

    def connect(self) -> bool:
        if not self.is_enabled():
            return False
        try:
            connections.connect(
                alias="default",
                host=settings.milvus_host,
                port=str(settings.milvus_port),
            )
            return True
        except Exception:
            return False

    def search_similar(
        self, *, project_id: int, embedding: list[float], limit: int = 1
    ) -> tuple[int | None, float]:
        if not embedding or not self.connect():
            return None, 0.0
        try:
            collection = self._ensure_collection(len(embedding))
            collection.load()
            results = collection.search(
                data=[embedding],
                anns_field="embedding",
                param={"metric_type": "COSINE", "params": {"nprobe": 10}},
                limit=limit,
                expr=f"project_id == {project_id}",
                output_fields=["requirement_id"],
            )
            if not results or not results[0]:
                return None, 0.0
            hit = results[0][0]
            return int(hit.entity.get("requirement_id")), float(hit.score)
        except Exception:
            return None, 0.0

    def insert_requirement(
        self, *, requirement_id: int, project_id: int, embedding: list[float]
    ) -> None:
        if not embedding or not self.connect():
            return
        try:
            collection = self._ensure_collection(len(embedding))
            collection.insert([[requirement_id], [project_id], [embedding]])
            collection.flush()
        except Exception:
            return

    def _ensure_collection(self, dimension: int) -> Collection:
        if utility.has_collection(settings.milvus_collection):
            return Collection(settings.milvus_collection)

        fields = [
            FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
            FieldSchema(name="requirement_id", dtype=DataType.INT64),
            FieldSchema(name="project_id", dtype=DataType.INT64),
            FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=dimension),
        ]
        schema = CollectionSchema(fields=fields, description="Requirement embeddings")
        collection = Collection(name=settings.milvus_collection, schema=schema)
        collection.create_index(
            field_name="embedding",
            index_params={"index_type": "AUTOINDEX", "metric_type": "COSINE", "params": {}},
        )
        return collection


milvus_store = MilvusVectorStore()
