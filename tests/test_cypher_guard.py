from helpers import HYDRADB, fresh_graph, run, skip_without_cypher

from selfgraph._cypher_guard import timeout_ms


def test_timeout_ms_clamps_a_timeout_too_large_for_milliseconds():
    assert timeout_ms(1e306) == 2**53 - 1
    assert timeout_ms(0.0001) == 1
    assert timeout_ms(0.3) == 300


@skip_without_cypher
def test_run_cypher_accepts_a_timeout_too_large_for_milliseconds():
    g = fresh_graph("huge-timeout")
    if HYDRADB:
        run(g.entities.create("One", "Row"))
        query = f"MATCH (a:Entity {{ns: '{g.namespace}'}}) RETURN 1 AS n"
    else:
        query = "RETURN 1 AS n"
    assert run(g.run_cypher(query, timeout=1e306)).rows == [{"n": 1}]
