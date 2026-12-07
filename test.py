
def test_valid(cldf_dataset, cldf_sqlite_database, cldf_logger):
    assert cldf_dataset.validate(log=cldf_logger)
    assert cldf_sqlite_database.query('select count(*) from mediatable')[0][0] == 1281
    assert cldf_sqlite_database.query('select count(*) from mediatable where cldf_id not in (select mediatable_cldf_id from sensetable_mediatable)')[0][0] == 783
