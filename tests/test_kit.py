"""Testes-padrão do molde de fetcher (identidade, CLI autônoma, convert, docs)."""

from quantilica.core.testing import FetcherKitTests


class TestKit(FetcherKitTests):
    package = "cvm_fetcher"
    source_id = "cvm"
