"""
Config global options
Options can be changed at run time. See test/test_wbi_backoff.py for usage example

Options::

    BACKOFF_MAX_TRIES: maximum number of tries of a SPARQL query, a login or a MediaWiki API call failing with a transient error
                       (see wbi_backoff and wbi_helpers.mediawiki_api_call()).
                       Default: 5
                       Set to None to retry indefinitely, or to 1 to disable the retries
    BACKOFF_MAX_VALUE: maximum number of seconds to wait before retrying. The wait doubles after each try (1, 2, 4... seconds)
                       up to this number. Also caps the delays asked with a Retry-After header (HTTP 429, rate limiting, maxlag).
                       Default: 3600 (one hour)
    MAXLAG_MAX_TIME:   maximum number of seconds a MediaWiki API call waits in all for the lag of the instance, when it is
                       refused because of the maxlag parameter. After each refusal, the call waits for the delay of the
                       Retry-After header (at least 5 seconds, or 30 for the lag of the Wikidata query service), without
                       growing, and raises a MaxRetriesReachedException once the next wait would go past this limit. These
                       tries are not counted in max_retries.
                       Default: None (wait as long as the lag lasts: on Wikidata, it can last for hours)
                       Set to a number of seconds to give up sooner, or to 0 to raise at the first refusal
    USER_AGENT:        Complementary user agent string used for http requests. Both to Wikibase api, query service and others.
                       See: https://foundation.wikimedia.org/wiki/Policy:User-Agent_policy
    TIMEOUT:           Timeout (in seconds) passed to every HTTP request, either a single value or a (connect, read) tuple.
                       Prevents a silent/unresponsive server from blocking the process indefinitely.
                       Set to None to disable (wait forever). Default: (5, 300)
    SPARQL_QUERY_TIMEOUT: Default maximum time, in seconds, the SPARQL endpoint may spend on a query of
                       wbi_helpers.execute_sparql_query() (and so of the fast run mode). See its query_timeout parameter.
                       Default: None (the limit of the endpoint, 60 seconds on the Wikidata Query Service)
    SPARQL_AUTH:       Default authentication used by wbi_helpers.execute_sparql_query() (and so by the fast run mode) when the
                       SPARQL endpoint is protected. Either a (username, password) tuple for HTTP Basic auth or any
                       requests.auth.AuthBase instance. Default: None (no authentication)
    MAX_REQUEST_SIZE:  Maximum size (in bytes) of the entity data sent by a write, once form-encoded. A larger write is
                       split into several edits: the first one with everything but the statements and as many statements as
                       fit, then the remaining statements. Use it with a Wikibase instance rejecting large requests with an
                       HTTP 413 error (e.g. Wikibase.cloud), with a margin for the other parameters of the request.
                       Default: None (never split)
    MAXLAG_WRITE:      maxlag parameter, in seconds, sent by wbi_helpers.mediawiki_api_call_helper() (so by the writes of the
                       library) with a write: the instance refuses the request while its lag is higher, and the request is
                       retried. See https://www.mediawiki.org/wiki/Manual:Maxlag_parameter
                       Default: 5, the value recommended for the Wikimedia wikis. Set to 0 to not send it
    MAXLAG_READ:       maxlag parameter sent with a read, one of the READ_ONLY_ACTIONS of wbi_helpers (e.g. wbgetentities).
                       A query with only meta modules (e.g. siteinfo or tokens), paraminfo and help are sent without maxlag.
                       Like the read_maxlag of Pywikibot: on Wikidata, the lag includes the lag of the query service, which reads
                       don't add to. The maxlag argument of mediawiki_api_call_helper() overrides both.
                       Default: 30. Set to 0 to not send it
"""

from typing import Any

config: dict[str, Any] = {
    'BACKOFF_MAX_TRIES': 5,
    'BACKOFF_MAX_VALUE': 3600,
    'MAXLAG_MAX_TIME': None,
    'USER_AGENT': None,
    'TIMEOUT': (5, 300),
    'MAXLAG_WRITE': 5,
    'MAXLAG_READ': 30,
    'PROPERTY_CONSTRAINT_PID': 'P2302',
    'DISTINCT_VALUES_CONSTRAINT_QID': 'Q21502410',
    'COORDINATE_GLOBE_QID': 'http://www.wikidata.org/entity/Q2',
    'CALENDAR_MODEL_QID': 'http://www.wikidata.org/entity/Q1985727',
    'MEDIAWIKI_API_URL': 'https://www.wikidata.org/w/api.php',
    'MEDIAWIKI_INDEX_URL': 'https://www.wikidata.org/w/index.php',
    'MEDIAWIKI_REST_URL': 'https://www.wikidata.org/w/rest.php',
    'SPARQL_ENDPOINT_URL': 'https://query.wikidata.org/sparql',
    'SPARQL_QUERY_TIMEOUT': None,
    'SPARQL_AUTH': None,
    'MAX_REQUEST_SIZE': None,
    'WIKIBASE_URL': 'http://www.wikidata.org',
    'DEFAULT_LANGUAGE': 'en',
    'DEFAULT_LEXEME_LANGUAGE': 'Q1860',
    'SPARQL_QUERY_LIMIT': 10000
}
