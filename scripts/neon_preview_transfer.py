#!/usr/bin/env python3
"""Guarded, one-transaction copy from the P-3a preview Neon DB to fresh P-3b."""
from __future__ import annotations

import os
import sys
from collections import defaultdict, deque

import psycopg
from psycopg import sql

SOURCE_DB = "bgprices"
SOURCE_ROLE = "bgprices_owner"
DEST_DB = "bgprices"
DEST_ROLE = "neondb_owner"
SOURCE_HOST = "ep-lively-firefly-ba39sjq6.c-8.eu-central-1.aws.neon.tech"
DEST_HOST = "ep-dark-leaf-bg6mibpw.c-9.eu-central-1.aws.neon.tech"
EXPECTED_TOTAL = 44177
CONFIRMATION = "IMPORT 44177 ROWS INTO spestoslav-fresh"

TABLES = (
    "branch_hours_exceptions", "branch_hours_schedules", "branch_weekly_hours",
    "catalog_retailers", "category_price_observations", "collection_sources",
    "current_prices", "grocery_catalog_identities", "grocery_groups",
    "inhabited_localities", "kolkostruva_categories", "locality_ekatte",
    "national_offers", "price_cache", "price_observations", "product_barcodes",
    "product_categories", "product_identification_requests", "product_images",
    "products", "promotions", "receipt_items", "receipt_jobs", "receipt_scans",
    "review_submissions", "store_branches", "technology_catalog_identities",
    "technology_groups", "user_submissions",
)
RENAMES = {
    "current_prices": {"observed_at": "legacy_price_timestamp"},
    "price_observations": {"collected_at": "legacy_price_timestamp"},
    "price_cache": {"collected_at": "legacy_price_timestamp"},
}
EXPLICIT_NULLS = {
    "current_prices": ("observed_at", "collected_at"),
    "price_observations": ("observed_at", "collected_at", "verified_at"),
    "national_offers": ("collected_at",),
    "category_price_observations": ("collected_at",),
    "price_cache": ("observed_at",),
}
MUST_REMAIN_EMPTY = ("price_cache",)


def ident(name):
    return sql.Identifier(name)


def connect(env_name):
    value = os.environ.get(env_name)
    if not value:
        raise RuntimeError(f"Required GitHub secret {env_name} is not configured.")
    return psycopg.connect(value, application_name="spestoslav-preview-transfer")


def identity(conn):
    with conn.cursor() as cur:
        cur.execute(
            "SELECT current_database(), current_user, current_schema()"
        )
        return cur.fetchone()


def validate_connections(src, dst):
    si, di = identity(src), identity(dst)
    if si != (SOURCE_DB, SOURCE_ROLE, "public"):
        raise RuntimeError(
            "Source identity mismatch; expected preview bgprices / bgprices_owner / public."
        )
    if di != (DEST_DB, DEST_ROLE, "public"):
        raise RuntimeError(
            "Destination identity mismatch; expected fresh bgprices / neondb_owner / public."
        )
    source_hosts = {SOURCE_HOST, SOURCE_HOST.replace(".c-", "-pooler.c-")}
    destination_hosts = {DEST_HOST, DEST_HOST.replace(".c-", "-pooler.c-")}
    if src.info.host not in source_hosts:
        raise RuntimeError("Source endpoint host does not match the approved P-3a preview branch.")
    if dst.info.host not in destination_hosts:
        raise RuntimeError("Destination endpoint host does not match the approved fresh P-3b branch.")
    return si, di


def counts(conn):
    with conn.cursor() as cur:
        cur.execute(
            "SELECT table_name FROM information_schema.tables "
            "WHERE table_schema='public' AND table_type='BASE TABLE'"
        )
        existing = {r[0] for r in cur.fetchall()}
        missing = sorted(set(TABLES) - existing)
        if missing:
            raise RuntimeError("Required public tables missing: " + ", ".join(missing))
        result = {}
        for table in TABLES:
            cur.execute(sql.SQL("SELECT count(*) FROM {}.{}").format(
                ident("public"), ident(table)))
            result[table] = cur.fetchone()[0]
        return result


def columns(conn, table):
    with conn.cursor() as cur:
        cur.execute("""
            SELECT column_name, is_nullable, column_default, is_identity, is_generated
            FROM information_schema.columns
            WHERE table_schema='public' AND table_name=%s
            ORDER BY ordinal_position
        """, (table,))
        return {
            r[0]: {
                "nullable": r[1] == "YES",
                "default": r[2],
                "identity": r[3] == "YES",
                "generated": r[4] != "NEVER",
            }
            for r in cur.fetchall()
        }


def mapping(src, dst, table, count):
    sc, dc = columns(src, table), columns(dst, table)
    pairs = []
    for source_col in sc:
        target_col = RENAMES.get(table, {}).get(source_col, source_col)
        if target_col not in dc:
            raise RuntimeError(
                f"{table}: source column {source_col} has no destination mapping."
            )
        if dc[target_col]["generated"]:
            raise RuntimeError(f"{table}: refusing to write generated column {target_col}.")
        pairs.append((source_col, target_col))
    mapped = {target for _, target in pairs}
    for target_col in EXPLICIT_NULLS.get(table, ()):
        if target_col not in dc:
            raise RuntimeError(f"{table}: expected timestamp field {target_col} is absent.")
        if target_col not in mapped:
            pairs.append((None, target_col))
            mapped.add(target_col)
    for col, meta in dc.items():
        if col in mapped or meta["generated"]:
            continue
        if not meta["nullable"] and meta["default"] is None and not meta["identity"]:
            if count:
                raise RuntimeError(
                    f"{table}: required destination column {col} has no source/default."
                )
    if table in MUST_REMAIN_EMPTY and count:
        raise RuntimeError(
            f"{table} now contains rows; its timestamp mapping needs review."
        )
    return pairs


def foreign_key_order(conn):
    with conn.cursor() as cur:
        cur.execute("""
            SELECT tc.table_name, ccu.table_name
            FROM information_schema.table_constraints tc
            JOIN information_schema.key_column_usage kcu
              ON tc.constraint_name=kcu.constraint_name
             AND tc.constraint_schema=kcu.constraint_schema
            JOIN information_schema.constraint_column_usage ccu
              ON ccu.constraint_name=tc.constraint_name
             AND ccu.constraint_schema=tc.constraint_schema
            WHERE tc.constraint_type='FOREIGN KEY'
              AND tc.table_schema='public'
              AND ccu.table_schema='public'
        """)
        edges = [
            (child, parent) for child, parent in cur.fetchall()
            if child in TABLES and parent in TABLES and child != parent
        ]
    parents = {t: set() for t in TABLES}
    children = defaultdict(set)
    for child, parent in edges:
        parents[child].add(parent)
        children[parent].add(child)
    ready = deque(sorted(t for t in TABLES if not parents[t]))
    ordered = []
    while ready:
        parent = ready.popleft()
        ordered.append(parent)
        for child in sorted(children[parent]):
            parents[child].discard(parent)
            if not parents[child]:
                ready.append(child)
    if len(ordered) != len(TABLES):
        raise RuntimeError("Foreign-key dependency cycle detected; no import attempted.")
    return ordered


def preflight(src, dst):
    si, di = validate_connections(src, dst)
    source_counts = counts(src)
    destination_counts = counts(dst)
    nonempty = {t: n for t, n in destination_counts.items() if n}
    if nonempty:
        raise RuntimeError(
            "Destination is not empty; refusing import: "
            + ", ".join(f"{k}={v}" for k, v in nonempty.items())
        )
    total = sum(source_counts.values())
    if total != EXPECTED_TOTAL:
        raise RuntimeError(
            f"Source row total changed: expected {EXPECTED_TOTAL}, found {total}."
        )
    for table, count in source_counts.items():
        mapping(src, dst, table, count)
    order = foreign_key_order(dst)
    print("READ-ONLY PREFLIGHT PASSED")
    print(f"Source: database={si[0]}, role={si[1]}, schema={si[2]}")
    print(f"Destination: database={di[0]}, role={di[1]}, schema={di[2]}")
    print(f"Application tables: {len(TABLES)}; source rows: {total}; destination rows: 0")
    for table in TABLES:
        print(f"{table}: {source_counts[table]}")
    print("Excluded source-only tables: flyway_schema_history (2), playing_with_neon (50)")
    print("Timestamp provenance mappings validated; unknown collection timestamps remain NULL.")
    print("No data was written.")
    return source_counts, order


def reset_sequences(dst):
    with dst.cursor() as cur:
        for table in TABLES:
            for col, meta in columns(dst, table).items():
                if not meta["identity"] and not (
                    meta["default"] and "nextval(" in meta["default"]
                ):
                    continue
                cur.execute(
                    "SELECT pg_get_serial_sequence(%s, %s)",
                    (f"public.{table}", col),
                )
                sequence = cur.fetchone()[0]
                if not sequence:
                    continue
                cur.execute(sql.SQL("SELECT max({}) FROM {}.{}").format(
                    ident(col), ident("public"), ident(table)))
                maximum = cur.fetchone()[0]
                if maximum is None:
                    cur.execute("SELECT setval(%s::regclass, 1, false)", (sequence,))
                else:
                    cur.execute(
                        "SELECT setval(%s::regclass, %s, true)", (sequence, maximum)
                    )


def import_all(src, dst, source_counts, order):
    inserted = {}
    with dst.transaction():
        if any(counts(dst).values()):
            raise RuntimeError("Destination changed after preflight; transaction aborted.")
        for table in order:
            expected = source_counts[table]
            if not expected:
                inserted[table] = 0
                continue
            pairs = mapping(src, dst, table, expected)
            source_cols = [s for s, _ in pairs if s is not None]
            target_cols = [t for _, t in pairs]
            select_stmt = sql.SQL("SELECT {} FROM {}.{}").format(
                sql.SQL(", ").join(map(ident, source_cols)),
                ident("public"), ident(table),
            )
            insert_stmt = sql.SQL("INSERT INTO {}.{} ({}) VALUES ({})").format(
                ident("public"), ident(table),
                sql.SQL(", ").join(map(ident, target_cols)),
                sql.SQL(", ").join(sql.Placeholder() for _ in target_cols),
            )
            copied = 0
            with src.cursor(name=f"transfer_{table}") as read_cur, dst.cursor() as write_cur:
                read_cur.itersize = 1000
                read_cur.execute(select_stmt)
                while True:
                    rows = read_cur.fetchmany(1000)
                    if not rows:
                        break
                    payload = []
                    for row in rows:
                        values = dict(zip(source_cols, row))
                        payload.append(tuple(
                            None if source_col is None else values[source_col]
                            for source_col, _ in pairs
                        ))
                    write_cur.executemany(insert_stmt, payload)
                    copied += len(rows)
            if copied != expected:
                raise RuntimeError(
                    f"{table}: copied {copied} rows, expected {expected}."
                )
            inserted[table] = copied
            print(f"Staged {table}: {copied} rows")
        reset_sequences(dst)
        actual = counts(dst)
        mismatches = {
            table: (source_counts[table], actual[table])
            for table in TABLES if source_counts[table] != actual[table]
        }
        if mismatches:
            raise RuntimeError("Post-copy row-count verification failed: " + str(mismatches))
    print("IMPORT COMMITTED; all table row counts match source.")
    print(f"Verified rows: {sum(inserted.values())}")


def main():
    mode = os.environ.get("TRANSFER_MODE", "preflight")
    src = connect("SOURCE_DATABASE_URL")
    dst = connect("DESTINATION_DATABASE_URL")
    try:
        src.execute("SET TRANSACTION ISOLATION LEVEL REPEATABLE READ, READ ONLY")
        source_counts, order = preflight(src, dst)
        if mode == "preflight":
            return
        # Close the read-only destination inspection transaction before opening
        # the single all-or-nothing write transaction below.
        dst.commit()
        if mode != "import":
            raise RuntimeError("Unknown TRANSFER_MODE; choose preflight or import.")
        if os.environ.get("CONFIRM_IMPORT") != CONFIRMATION:
            raise RuntimeError("Import confirmation text does not match; no data was written.")
        import_all(src, dst, source_counts, order)
    finally:
        src.close()
        dst.close()


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(
            f"TRANSFER FAILED SAFELY: {type(exc).__name__}: {exc}",
            file=sys.stderr,
        )
        sys.exit(1)
