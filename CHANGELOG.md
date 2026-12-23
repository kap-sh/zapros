# Changelog

## [0.30.0](https://github.com/kap-sh/zapros/compare/v0.29.0...v0.30.0) (2026-12-23)


### Bug Fixes

* do not lose connection slots when requests are cancelled ([3ad1da6](https://github.com/kap-sh/zapros/commit/3ad1da6d009ea32b1759c4583bb79cddd85d57a1))
* **security:** ignore HTTP_PROXY under CGI and match NO_PROXY on domain boundaries ([dde1cb9](https://github.com/kap-sh/zapros/commit/dde1cb9bb08de3d427e278874b00945664c02d7f))

## [0.29.0](https://github.com/kap-sh/zapros/compare/v0.28.0...v0.29.0) (2026-12-14)


### Bug Fixes

* call the next handler in ProxyMiddleware ([3962d2e](https://github.com/kap-sh/zapros/commit/3962d2e19c9ab43d6b82019226c9b6d80c839275))
* connect with a timeout under uvloop ([ad01ff5](https://github.com/kap-sh/zapros/commit/ad01ff58bab29e88c71f4847bbd658052ebb703f))
* map TLS handshake errors of the sync transport ([5ffbef7](https://github.com/kap-sh/zapros/commit/5ffbef767cfd029a4f933767c511d76fff7f4981))
* **security:** pool proxy tunnels per proxy credentials ([67a5f9c](https://github.com/kap-sh/zapros/commit/67a5f9c1f253942e124f44cdc0d6b76abba0629a))
* **security:** pool SOCKS5 connections per target ([0eadd93](https://github.com/kap-sh/zapros/commit/0eadd935d7577876378464a627a869c5fef7e69c))
* send the whole TLS write on upgraded streams ([3be35ce](https://github.com/kap-sh/zapros/commit/3be35ce2eb55e83c8b29f1e19fe8100a27bf57be))

## [0.28.0](https://github.com/kap-sh/zapros/compare/v0.27.0...v0.28.0) (2026-11-19)


### Bug Fixes

* **security:** decompress zstd responses lazily ([f1adaeb](https://github.com/kap-sh/zapros/commit/f1adaebc35c528b629f23772b01d4fe57404546b))
* **tests:** pin pyodide version ([69bf045](https://github.com/kap-sh/zapros/commit/69bf045db22ea6b98c249e4450772b5ca965ef74))

## [0.27.0](https://github.com/kap-sh/zapros/compare/v0.26.0...v0.27.0) (2026-11-07)


### Bug Fixes

* keep repeated query parameter names when merging the URL ([#60](https://github.com/kap-sh/zapros/issues/60)) ([1bfd20b](https://github.com/kap-sh/zapros/commit/1bfd20badbdd311d2843088e5eed011ff4b253ac))


### Chores

* bump codspeed versoin ([66f1438](https://github.com/kap-sh/zapros/commit/66f1438f97af83da26a602eea5674d41325bd719))

## [0.26.0](https://github.com/kap-sh/zapros/compare/v0.25.0...v0.26.0) (2026-11-05)


### ⚠ BREAKING CHANGES

* **caching:** migrate CacheMiddleware to hishel v2

### Features

* **caching:** migrate CacheMiddleware to hishel v2 ([b29fc2a](https://github.com/kap-sh/zapros/commit/b29fc2a0091f874e45e426b5b3b98eb2f851911c))

## [0.25.0](https://github.com/kap-sh/zapros/compare/v0.24.0...v0.25.0) (2026-10-29)


### Performance Improvements

* **io:** enable TCP_NODELAY on sync connections ([afeb02b](https://github.com/kap-sh/zapros/commit/afeb02b9e334b453ac7757640ee11a86cb28e44b))

## [0.24.0](https://github.com/kap-sh/zapros/compare/v0.23.0...v0.24.0) (2026-10-29)


### Bug Fixes

* **std:** reuse connection when closing an unread empty-body response ([772bb54](https://github.com/kap-sh/zapros/commit/772bb54f133be179dc527104e87fbf53136e1543))

## [0.23.0](https://github.com/kap-sh/zapros/compare/v0.22.0...v0.23.0) (2026-10-23)


### ⚠ BREAKING CHANGES

* **std:** remove deprecated StdNetworkHandler arguments

### Features

* **h2:** add experimental flag `http2_bidirectional_experimental` ([64045c1](https://github.com/kap-sh/zapros/commit/64045c166db984e31bc823fb2dc59f0db88e60d2))
* **std:** allow overriding http2_bidirectional_experimental per request ([83d2a48](https://github.com/kap-sh/zapros/commit/83d2a4827bd5314e664d9a0a1d941f5ff9a83f48))
* **std:** support per-request handler overrides via context["handler_overrides"] ([59d9865](https://github.com/kap-sh/zapros/commit/59d98650c2467795bd9214a827bfecc5d9ed43a2))


### Bug Fixes

* accept bodies that are both sync and async iterators ([ef94cba](https://github.com/kap-sh/zapros/commit/ef94cba84386e4eba01ffe67ea66f8a6fe9bcafb))


### Refactors

* **std:** remove deprecated StdNetworkHandler arguments ([daae03c](https://github.com/kap-sh/zapros/commit/daae03cd8df5cec8d969f076f39f0ea362692879))

## [0.22.0](https://github.com/kap-sh/zapros/compare/v0.21.0...v0.22.0) (2026-10-22)


### Bug Fixes

* **http1:** don't reuse idle connections closed by the server ([#62](https://github.com/kap-sh/zapros/issues/62)) ([c2c34f8](https://github.com/kap-sh/zapros/commit/c2c34f88f74d2a56350f791ab421961d202667e1))


### Performance Improvements

* **pyreqwest:** set request headers in a single bulk call ([#63](https://github.com/kap-sh/zapros/issues/63)) ([8892195](https://github.com/kap-sh/zapros/commit/8892195611604af930eac651c2b8813a050b4bd0))

## [0.21.0](https://github.com/kap-sh/zapros/compare/v0.20.0...v0.21.0) (2026-10-12)


### Features

* add support for Python 3.15.0 ([610e1e2](https://github.com/kap-sh/zapros/commit/610e1e2a7f87d735832469bf957615f82fac141a))
* **http1:** support Expect: 100-continue ([fa17c45](https://github.com/kap-sh/zapros/commit/fa17c45b1decbdd63d2393a0967a4d75e7c0278b))


### Bug Fixes

* honor read timeout on start_tls streams ([06c08c7](https://github.com/kap-sh/zapros/commit/06c08c787c6e45054ffedf1f11faf212dd8d9c18))
* map asyncio.TimeoutError to timeout errors on Python 3.10 ([978f910](https://github.com/kap-sh/zapros/commit/978f910b9acac52ab73182bf0de6acb96903d247))
* **models:** treat chunk_size as up to, not exact ([ffe4d03](https://github.com/kap-sh/zapros/commit/ffe4d03d7a3abdc699822f9e1d238fc35e28e191))


### Chores

* use uv's UV_PYTHON for ci ([90d7543](https://github.com/kap-sh/zapros/commit/90d75431d5e1d08d1a9e3a7a15da17006d45e357))

## [0.20.0](https://github.com/kap-sh/zapros/compare/v0.19.0...v0.20.0) (2026-10-04)


### Bug Fixes

* close redirect responses when request construction fails ([#56](https://github.com/kap-sh/zapros/issues/56)) ([6ff02bb](https://github.com/kap-sh/zapros/commit/6ff02bb1ae86824cabcb04d04a1d3cc7144eedf5))

## [0.19.0](https://github.com/kap-sh/zapros/compare/v0.18.0...v0.19.0) (2026-09-24)


### Bug Fixes

* **pyodide:** do not forward Transfer-Encoding: chunked to fetch ([78b84be](https://github.com/kap-sh/zapros/commit/78b84be64ed34dd58446df5bf73eab05f779da2e))
* **pyodide:** handle jsnull response body on Pyodide &gt;= 0.28 ([a0d4621](https://github.com/kap-sh/zapros/commit/a0d462179487adc1afe831d937f3bc8925e49c27))

## [0.18.0](https://github.com/kap-sh/zapros/compare/v0.17.0...v0.18.0) (2026-09-24)


### Bug Fixes

* build pyreqwest client eagerly to fix concurrent first-request race ([#53](https://github.com/kap-sh/zapros/issues/53)) ([8995617](https://github.com/kap-sh/zapros/commit/899561793f745d0ef28cec7e7970c26bd512e10e))
* drop unnecessary Headers object creations inside connection_wants_close ([#48](https://github.com/kap-sh/zapros/issues/48)) ([86becc2](https://github.com/kap-sh/zapros/commit/86becc20e1e7ec879116b8c40ba1aefc4af0208d))
* **pyodide:** do not send empty bytes body to fetch ([c7a6373](https://github.com/kap-sh/zapros/commit/c7a637308bb7507fbafeae29a349fb86c2b78d45))


### Chores

* **ai:** add an agent skill + claude plugin ([e5dbcc2](https://github.com/kap-sh/zapros/commit/e5dbcc2af40cbeca5dddafe99420ecba8d8989ba))
* replace casefold with lower for headers ([#52](https://github.com/kap-sh/zapros/issues/52)) ([a581c13](https://github.com/kap-sh/zapros/commit/a581c13465f9915258eb004c219b340eed083957))

## [0.17.0](https://github.com/kap-sh/zapros/compare/v0.16.0...v0.17.0) (2026-08-26)


### Features

* add support for request trailing headers ([#46](https://github.com/kap-sh/zapros/issues/46)) ([ce11928](https://github.com/kap-sh/zapros/commit/ce11928a03f49b3073469c8a5c654a5c8258023c))


### Documentation

* remove redundant doc files ([e4c4885](https://github.com/kap-sh/zapros/commit/e4c4885c5c1e176b302c31b5b16d3f40494ea7ad))
* remove the newborn part from the readme ([6a73dc9](https://github.com/kap-sh/zapros/commit/6a73dc9788ae99b12fb30cbf5867145f36a240b2))

## [0.16.0](https://github.com/kap-sh/zapros/compare/v0.15.0...v0.16.0) (2026-07-04)


### Bug Fixes

* **asyncio:** await transport teardown on stream close ([2c40db3](https://github.com/kap-sh/zapros/commit/2c40db36557e830fb79d6a30002f5cfb9832b26d))

## [0.15.0](https://github.com/kap-sh/zapros/compare/v0.14.0...v0.15.0) (2026-06-24)


### Features

* add support for QUERY method ([ad50afa](https://github.com/kap-sh/zapros/commit/ad50afa7e6f2d6870f69dafd08c1df9d85a024a8))
* allow to set handler per-request ([b6919a6](https://github.com/kap-sh/zapros/commit/b6919a6d6b60934d9cdc4b6ddb95ae0e08d4a100))

## [0.14.0](https://github.com/kap-sh/zapros/compare/v0.13.0...v0.14.0) (2026-06-23)


### Bug Fixes

* **security:** limit Content-Encoding layers to 5 ([7971fbc](https://github.com/kap-sh/zapros/commit/7971fbca9707eb01455ca2d73416ac091f96908b))
* **security:** protect streaming responses from zip bombs ([9b59fa6](https://github.com/kap-sh/zapros/commit/9b59fa65857734599c34b0b3dff4c2b62293a68d))

## [0.13.0](https://github.com/kap-sh/zapros/compare/v0.12.0...v0.13.0) (2026-06-06)


### Features

* allow extra items in request and response contextes ([339be31](https://github.com/kap-sh/zapros/commit/339be316cb928d2e1b22edf206e44e2fb3f18af1))
* **types:** allow None for Request's content-type arguments ([c7625fa](https://github.com/kap-sh/zapros/commit/c7625fa2a08ba91217419ae9e08fc251eea8e19b))

## [0.12.0](https://github.com/kap-sh/zapros/compare/v0.11.1...v0.12.0) (2026-05-19)


### Features

* add status class helpers on Response ([#36](https://github.com/kap-sh/zapros/issues/36)) ([61a4f27](https://github.com/kap-sh/zapros/commit/61a4f27409972c4d9c45e2b99e4ae6973e835c5d))
* add support for HTTP/2 ([#37](https://github.com/kap-sh/zapros/issues/37)) ([5e7d47d](https://github.com/kap-sh/zapros/commit/5e7d47d446c7eae187eec2a7a6fd9ac96ff5e5e1))
* expose request on Response ([cf00e82](https://github.com/kap-sh/zapros/commit/cf00e829181f9d950b6eee1d6f751e9e4db04609))
* raise StreamExhausted when reading exhausted response stream ([dfacd4f](https://github.com/kap-sh/zapros/commit/dfacd4f39e2e350eb6e967c4dee65ab4b18cec71))


### Bug Fixes

* **docs:** update the hishel references ([f840441](https://github.com/kap-sh/zapros/commit/f8404412c9aef2d0e1e72f6a0fe3a05a05f349a6))


### Chores

* make test script to pass additional arguments to pytest ([83f1c10](https://github.com/kap-sh/zapros/commit/83f1c10598248834b3bd9e58fa1f7e9f3c92a278))


### Documentation

* add pronunciation guide ([553a812](https://github.com/kap-sh/zapros/commit/553a812407e653b868900d900adc13a2dd0b59db))
* use router.add instead of Mock.mount for better formatting ([34c54e4](https://github.com/kap-sh/zapros/commit/34c54e4a069e6bbfe2eb9773997c526f40f2e57b))


### Refactors

* **handlers:** abstract connections from std handlers ([a29f728](https://github.com/kap-sh/zapros/commit/a29f72828e807e7dbb09380e1f1d3040780fa0a5))
* **handlers:** consolidate timeout helpers in _common ([f62ff18](https://github.com/kap-sh/zapros/commit/f62ff18655d4e28332eefb555a8b96231db0725e))
* **handlers:** deduplicate the broken connection error ([a7e0d6c](https://github.com/kap-sh/zapros/commit/a7e0d6ca7897140060398d98d9ee79a26d9e4b1f))
* **handlers:** streamline HTTP request-line target construction ([88238dd](https://github.com/kap-sh/zapros/commit/88238dd84d057eafacb7b9f318cee9e985e3f1dd))

## [0.11.1](https://github.com/kap-sh/zapros/compare/v0.11.0...v0.11.1) (2026-05-05)


### Bug Fixes

* ssl_handshake_timeout is only meaningful with ssl ([#34](https://github.com/kap-sh/zapros/issues/34)) ([f35c63b](https://github.com/kap-sh/zapros/commit/f35c63bfbe3975ebee3b2de7cbf51a3bb1ffc1d0))


### Documentation

* add missing sync examples in websocket page ([a657026](https://github.com/kap-sh/zapros/commit/a657026f0aeea5b485a76eb1191d4190f9a931fe))

## [0.11.0](https://github.com/kap-sh/zapros/compare/v0.10.0...v0.11.0) (2026-05-05)


### Features

* add support for uvloop ([b1d55be](https://github.com/kap-sh/zapros/commit/b1d55be42dab5ccd36904312047c7267e2a4edd7))
* add support for WebSockets ([#31](https://github.com/kap-sh/zapros/issues/31)) ([ee25c6a](https://github.com/kap-sh/zapros/commit/ee25c6a6cf6063fd7fcf73ead0cecf689091a19c))
* allow PathMatcher to match url using regex ([#29](https://github.com/kap-sh/zapros/issues/29)) ([c61e454](https://github.com/kap-sh/zapros/commit/c61e454b2862412393e7ddda73b0584e493f8dec))
* **asgi:** add Trio backend support to AsgiHandler ([1ed340f](https://github.com/kap-sh/zapros/commit/1ed340f7e35770b719f85f27da74e876c9099f6d))


### Chores

* add parser for Connection header ([367e402](https://github.com/kap-sh/zapros/commit/367e40230252435d36b126e22ff845a294af260d))
* explicitly set build-system in pyproject.toml ([aaa6e56](https://github.com/kap-sh/zapros/commit/aaa6e56b6949db08c31a1ccb891952ed136c26ed))


### Refactors

* simplify asgi handler by buffering the bodies ([b84e1e1](https://github.com/kap-sh/zapros/commit/b84e1e1067a7b6fec156333d51cc1a771843d458))

## [0.10.0](https://github.com/kap-sh/zapros/compare/v0.9.0...v0.10.0) (2026-04-27)


### Features

* add mock call tracking helpers ([#27](https://github.com/kap-sh/zapros/issues/27)) ([f86c588](https://github.com/kap-sh/zapros/commit/f86c588f9858c6ed010d4274eec12b5d1fda7131))
* **client:** add base_url parameter for URL resolution ([2274816](https://github.com/kap-sh/zapros/commit/2274816208a6966723bf34972a4571b2cc348fa4))


### Bug Fixes

* make mypy happy with base handler shape ([6490251](https://github.com/kap-sh/zapros/commit/6490251e4aaf674cf44ff76bc7c7b7eee06cf476))


### Documentation

* Improve wording of what `mock_http` patches ([#26](https://github.com/kap-sh/zapros/issues/26)) ([fab280c](https://github.com/kap-sh/zapros/commit/fab280ccd58a38e420989f5b6ce7dcd1bc005484))
* mock_http should be used as sync context manager ([#23](https://github.com/kap-sh/zapros/issues/23)) ([fd3063c](https://github.com/kap-sh/zapros/commit/fd3063c6c1f5b42f401cd31dad57f1f18092e75b))
* separate matchers documentation ([6065c3b](https://github.com/kap-sh/zapros/commit/6065c3bad47b1bef3fbacbf48c6b737c34f2ebac))
* suggest avoiding ([2b67277](https://github.com/kap-sh/zapros/commit/2b6727722b23ac69707866cd36fc7dfab1b5ea34))

## [0.9.0](https://github.com/kap-sh/zapros/compare/v0.8.0...v0.9.0) (2026-04-24)


### Bug Fixes

* **pyodide:** strip out content-encoding header as fetch always decompresses ([14ef378](https://github.com/kap-sh/zapros/commit/14ef378cefa38a65207bcb6e0d9c725fb494f86d))


### Documentation

* fix the browser example, use CORS-free endpoint ([1f9e0ab](https://github.com/kap-sh/zapros/commit/1f9e0ab97eafaf12f8e1a95d005abddc5a86513d))

## [0.8.0](https://github.com/kap-sh/zapros/compare/v0.7.0...v0.8.0) (2026-04-24)


### Chores

* add CI test for pyodide support ([3c03a8f](https://github.com/kap-sh/zapros/commit/3c03a8f4200f57e25cd36c2898fe523e1bf0766d))
* release 0.8.0 ([3966f38](https://github.com/kap-sh/zapros/commit/3966f38ec6924fdbd1ddd4d63d5953c324f0333b))


### Documentation

* document how to use zapros in browser ([c5ee3dc](https://github.com/kap-sh/zapros/commit/c5ee3dcb1943ae7df7f0ff54cca2bb321999ef08))

## [0.7.0](https://github.com/kap-sh/zapros/compare/v0.6.0...v0.7.0) (2026-04-19)


### ⚠ BREAKING CHANGES

* **models:** split Response.content into _source and _content

### Features

* add ContentType header parsing and validation ([43984d5](https://github.com/kap-sh/zapros/commit/43984d556ba334351ab86c35df4d356e23a7e11a))
* add Response.consumed flag ([6ff277b](https://github.com/kap-sh/zapros/commit/6ff277b7a7a7d20f87e3e849e9fc4d9acbb9dc8c))


### Bug Fixes

* **caching:** properly handle cases when body was consumed before reaching cache ([d68cbc0](https://github.com/kap-sh/zapros/commit/d68cbc0c58f63e5121fb47ef4e8ac8e248ffd898))


### Chores

* bump ry version, simplify ry.yml ([ed05152](https://github.com/kap-sh/zapros/commit/ed051528aae87dcb1384a027caf8b9bf7787f6cb))
* disable release-please prerelease mode ([7fe0f3a](https://github.com/kap-sh/zapros/commit/7fe0f3aea51a25940c51b07dd312aac9283afa55))
* generate more sync code ([ef19b40](https://github.com/kap-sh/zapros/commit/ef19b40741975c954457b96e8264d1f371754255))


### Documentation

* fix typo in cassettes page ([4d086bc](https://github.com/kap-sh/zapros/commit/4d086bcbe574947ba74f6c9daae7637404d5ceaf))


### Refactors

* **cassettes:** deprecate Cassette, move some arguments to CassetteMiddleware ([a2e4eeb](https://github.com/kap-sh/zapros/commit/a2e4eeb9bdad964813c49e85de693ea26f4e3c40))
* **internal:** rename _source to _content ([1793b9b](https://github.com/kap-sh/zapros/commit/1793b9bb3a4fbb423f8324ec8a48603dda9500f2))
* **models:** split Response.content into _source and _content ([be45aea](https://github.com/kap-sh/zapros/commit/be45aead4f2c8482b4d36a9227959e5d7ea3774c))
* simplify cassette url normalizer ([1f0a304](https://github.com/kap-sh/zapros/commit/1f0a30403629a000b15d2b7472a044ab3b732165))
* simplify zapros to hishel conversion ([62e9f83](https://github.com/kap-sh/zapros/commit/62e9f83e74f857c1d74d7af3a0e87f018f69cf25))

## [0.6.0](https://github.com/kap-sh/zapros/compare/v0.5.1...v0.6.0) (2026-04-12)


### Features

* add support for trio ([e4c2469](https://github.com/kap-sh/zapros/commit/e4c24692f0c2dcf4aa8ec64b440cc46cecb6f42d))
* better exceptions mapping ([79ecc9c](https://github.com/kap-sh/zapros/commit/79ecc9cf0648dfc98c696f63eb9a5b6c1dbfb505))


### Chores

* bump ry version, get rid of bunch of ids ([5c166f8](https://github.com/kap-sh/zapros/commit/5c166f8b50bf8261469e7b9cfe253e1401a89837))
* bump ry version, tidy up tests ([311871f](https://github.com/kap-sh/zapros/commit/311871f3bc5832f27898d0f258dda87dc4190172))
* update uv.lock ([daff37b](https://github.com/kap-sh/zapros/commit/daff37beea572337b930d793f03e7733b0b5e6fa))

## [0.5.1](https://github.com/kap-sh/zapros/compare/zapros-v0.5.0...zapros-v0.5.1) (2026-04-08)


### Features

* add support for socks proxy ([550a483](https://github.com/kap-sh/zapros/commit/550a483c8f2064fb7a4a2909f23bcf0b055acdf0))
* **api:** add DNSResolutionError ([e88f282](https://github.com/kap-sh/zapros/commit/e88f2824a0d61f26a8410004a7bbd1c2bed2286a))
* **api:** add SSLError ([6763281](https://github.com/kap-sh/zapros/commit/6763281b1b40227e671435bc2a8008e3facf527c))
* **api:** add support for Response.raise_for_status ([a4f6784](https://github.com/kap-sh/zapros/commit/a4f678447f645481352da0a7b97c90cb5ace730e))
* replace unasync script with ry ([6761cd1](https://github.com/kap-sh/zapros/commit/6761cd175160d95713de1436216fa2ed8e977c6d))


### Bug Fixes

* do not buffer the response data in `iter_bytes` ([ef93fd1](https://github.com/kap-sh/zapros/commit/ef93fd19229cf8268cdded23eaa23a4b4018c1a9))

## [0.5.0](https://github.com/kap-sh/zapros/compare/zapros-v0.4.0...zapros-v0.5.0) (2026-04-04)


### ⚠ BREAKING CHANGES

* deprecate `atext` and `ajson` helpers

### Features

* add ZaprosError ([e7ecaea](https://github.com/kap-sh/zapros/commit/e7ecaeaa8d19be2527ea1cc513e942f42ff686af))
* expose `AsyncIOTransport` and `SyncTransport` classes ([0b6ef8a](https://github.com/kap-sh/zapros/commit/0b6ef8aba4bf646694647afd045f9d1d070a25ea))


### Documentation

* add docs for std handlers ([eac0ca1](https://github.com/kap-sh/zapros/commit/eac0ca1ccea26d17967626ef21e85065e9ff59fc))


### Code Refactoring

* deprecate `atext` and `ajson` helpers ([0ed8d08](https://github.com/kap-sh/zapros/commit/0ed8d08a1a2ce78434778d9f05fd9edec32bcf6c))

## [0.4.0](https://github.com/kap-sh/zapros/compare/zapros-v0.3.0...zapros-v0.4.0) (2026-04-04)


### ⚠ BREAKING CHANGES

* **types:** improve handler type annotations and deprecate misnamed middlewares

### Features

* add `ProxyMiddleware` ([495053e](https://github.com/kap-sh/zapros/commit/495053ee43e3c3009cc861f36e8ec4a0c0c074e3))
* **io:** add pluggable network transports ([408ddde](https://github.com/kap-sh/zapros/commit/408dddeb30c509c19403fc49a15209df181319e8))
* **io:** properly handle TLS-in-TLS upgrades ([408ddde](https://github.com/kap-sh/zapros/commit/408dddeb30c509c19403fc49a15209df181319e8))


### Bug Fixes

* **handlers:** handle 101 websocket upgrade responses ([035eb2e](https://github.com/kap-sh/zapros/commit/035eb2eae3e18cef4f00b322448c6801077e41a4))
* make connection pooling proxy-aware ([3c64504](https://github.com/kap-sh/zapros/commit/3c64504b7369f2cf9e682815f1ae99de20f88034))
* **pool:** narrow down some broad type catches ([db5cb6c](https://github.com/kap-sh/zapros/commit/db5cb6c02ecb0513747be1afa273b286619f186c))
* **proxies:** respect credentials in the proxy url ([5852aa6](https://github.com/kap-sh/zapros/commit/5852aa611887158a4284d5c65185e1c73d7e403e))
* remove body-related arguments from get and head methods ([37fc100](https://github.com/kap-sh/zapros/commit/37fc100c020df6b36cc5334dc11b8ec54ec3a82c))
* return usable handoff transport for 101 responses ([78a0a1e](https://github.com/kap-sh/zapros/commit/78a0a1e5096995f007a7454528b1ced15ed7aba0))
* **types:** correct `next_handler` type annotations in handlers ([f174810](https://github.com/kap-sh/zapros/commit/f17481082522d8276d5969d753fd9b631a112f55))
* **types:** improve handler type annotations and deprecate misnamed middlewares ([2376086](https://github.com/kap-sh/zapros/commit/2376086b4e4c385cbb9f970d8d3853ca189a353a))


### Documentation

* add docs for proxies ([5852aa6](https://github.com/kap-sh/zapros/commit/5852aa611887158a4284d5c65185e1c73d7e403e))

## [0.3.0](https://github.com/kap-sh/zapros/compare/zapros-v0.2.3...zapros-v0.3.0) (2026-03-21)


### Features

* add URLSearchParams to public API ([739c2ac](https://github.com/kap-sh/zapros/commit/739c2ac4f1754becb33140cd6a58fb366e9317b4))
* **perf:** use happy eyeballs by default in async handler ([793f2a2](https://github.com/kap-sh/zapros/commit/793f2a277fc20c0199c1bb612942e5894b0c500c))


### Bug Fixes

* ensure Response.aclose/close properly releases stream resources ([4d08138](https://github.com/kap-sh/zapros/commit/4d081383e23ca6de4ddc8d8fbf0fd37eb0f9373b))


### Documentation

* add async/sync separation guide with error links ([6841ef6](https://github.com/kap-sh/zapros/commit/6841ef6e4c6e76813799365bb3c7a50f8ebfaff5))
* add basic benchmark example ([89e711f](https://github.com/kap-sh/zapros/commit/89e711fb6c905accdd2d62c50a0aadab63f5c876))
* add OAuth authorization code flow example ([e286ec9](https://github.com/kap-sh/zapros/commit/e286ec9d3466cef716432f4dce15b3b49d8147e8))
* fix caching feature name ([a575bbe](https://github.com/kap-sh/zapros/commit/a575bbe0e286975c3ce17162f4c9e34cc18c4045))


### Miscellaneous Chores

* release 0.3.0 ([9eae1b3](https://github.com/kap-sh/zapros/commit/9eae1b372b0e7a42474b1fb6fcec41babd7b2242))

## [0.2.3](https://github.com/kap-sh/zapros/compare/zapros-v0.2.2...zapros-v0.2.3) (2026-03-14)


### Bug Fixes

* do not try to import pyreqwest on python3.10 ([fb968d7](https://github.com/kap-sh/zapros/commit/fb968d71a558938b528f3d8081f5205a3f881bca))
* fix support for python3.10 ([0205dd1](https://github.com/kap-sh/zapros/commit/0205dd1b4d81444e5671a56bed503025a1334d12))

## [0.2.2](https://github.com/kap-sh/zapros/compare/zapros-v0.2.1...zapros-v0.2.2) (2026-03-14)


### Documentation

* fix the github link ([896d993](https://github.com/kap-sh/zapros/commit/896d993eac8cae667bd82dc71b3a151681f06cc2))

## [0.2.1](https://github.com/kap-sh/zapros/compare/zapros-v0.2.0...zapros-v0.2.1) (2026-03-14)


### Features

* initial release ([35b7dc5](https://github.com/kap-sh/zapros/commit/35b7dc5b931c1dbea788e1076652847543c31acb))

## [0.2.0](https://github.com/kap-sh/zapros/compare/v0.1.1...v0.2.0) (2026-03-14)


### Features

* initial release ([35b7dc5](https://github.com/kap-sh/zapros/commit/35b7dc5b931c1dbea788e1076652847543c31acb))

## 0.1.0 (2026-03-13)


### Features

* add default handler ([c216d8b](https://github.com/kap-sh/zapros/commit/c216d8bc0d2333188b67d3a382a5121cc98b8e03))
* add pyreqwest backend ([0533d82](https://github.com/kap-sh/zapros/commit/0533d82aa085b95c0731cd5822ea222b67d45a53))
* add support for multipart ([459f209](https://github.com/kap-sh/zapros/commit/459f209b1c6d0bdf13e34d8d9b9e730e0af543d7))
