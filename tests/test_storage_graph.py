from __future__ import annotations

from devspan.models import EntityRef, EntityType
from devspan.storage import Storage


def test_traverse_uses_and_suggest(storage: Storage) -> None:
    # Build a small uses graph: ui -> api -> db
    storage.create_entity(EntityType.COMPONENT, "db", description="Postgres")
    storage.create_entity(EntityType.COMPONENT, "api", description="REST API", uses=["db"])
    storage.create_entity(EntityType.COMPONENT, "ui", description="Frontend", uses=["api"])

    storage.upsert_subtopic(
        EntityRef(type=EntityType.COMPONENT, slug="db", subtopic="overview"),
        "We use postgres. Add login and session handling flow uses sessions here.",
    )
    storage.upsert_subtopic(
        EntityRef(type=EntityType.COMPONENT, slug="api", subtopic="overview"),
        "API layer for Add login and session handling flow .",
    )

    storage.create_entity(EntityType.TASK, "login", description="", scaffold=False)
    storage.upsert_subtopic(
        EntityRef(type=EntityType.TASK, slug="login", subtopic="notes"),
        "Add login and session handling flow",
    )
    # Link task initially to ui so anchors pick it up
    storage.link_task("login", ["component:ui"])

    # Suggestions should surface reachable components (api, db) via graph + FTS
    suggestions = storage.suggest_task_links("login", depth=3, top_k=5)
    refs = [s["ref"] for s in suggestions]
    # At minimum the api/db subtopics should be proposed
    assert any("component:api" in r or "component:db" in r for r in refs), f"suggestions were {refs}"

    # Direct traverse helper
    reachable = storage.traverse_uses(["ui"], depth=2)
    assert "api" in reachable and "db" in reachable


def test_suggest_matches_ordinary_task_description(storage: Storage) -> None:
    component = EntityType.COMPONENT
    storage.create_entity(component, "db", description="Postgres")
    storage.create_entity(component, "api", description="REST API", uses=["db"])
    storage.create_entity(component, "ui", description="Frontend", uses=["api"])
    storage.create_entity(component, "billing", description="Not a dependency of ui")
    gotcha = "Session tokens expire after 15 minutes; refresh before retrying login."
    for slug in ("ui", "api", "billing"):
        storage.upsert_subtopic(
            EntityRef(type=component, slug=slug, subtopic="gotchas"), gotcha
        )
    storage.upsert_subtopic(
        EntityRef(type=component, slug="db", subtopic="overview"),
        "Holds the login audit table.",
    )
    storage.create_entity(
        EntityType.TASK, "login", description="Fix login failure when session tokens expire"
    )
    storage.link_task("login", ["component:ui"])

    suggestions = storage.suggest_task_links("login")

    # Best match first. Excludes ui (already linked), billing (unreachable),
    # and every unedited starter note.
    assert [s["ref"] for s in suggestions] == [
        "component:api/gotchas",
        "component:db/overview",
    ]
    assert suggestions[0]["score"] > suggestions[1]["score"]
    assert [s["ref"] for s in storage.suggest_task_links("login", top_k=1)] == [
        "component:api/gotchas"
    ]
