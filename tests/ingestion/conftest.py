"""采集和目录测试的夹具：按需把回滚事务里的会话交给 support.py 的适配层。

tests/ingestion/ 里大半是纯解析器、DNS 和 URL 检查单测，根本不碰数据库。
用 request.getfixturevalue 按需取 db_session，纯逻辑单测在没起 PostgreSQL 时也能直接跑。
"""

import pytest

from tests.ingestion import support


@pytest.fixture(autouse=True)
def legacy_session(request: pytest.FixtureRequest):
    support.GET_SESSION = lambda: request.getfixturevalue("db_session")
    yield
    support.GET_SESSION = None
