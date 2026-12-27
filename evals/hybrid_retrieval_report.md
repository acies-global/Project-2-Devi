# RAG Retrieval Evaluation Report

**Retrieval method:** Hybrid

**Generated:** 2026-12-27T08:13:54+05:30

## 1. Evaluation Overview

| Metric | Value |
|---|---:|
| Total questions | 55 |
| Answerable questions | 50 |
| Unanswerable questions | 5 |
| Top K | 5 |
| Candidate K | 20 |

## 2. Evaluation Methodology

A retrieved chunk is considered relevant only when its source matches the expected source file and its text contains the expected evidence.

Unanswerable questions are excluded from Recall@K and MRR.

## 3. Evaluation Metrics

### Recall@5

37 / 50 = 0.7400 (74.00%)

### Mean Reciprocal Rank (MRR)

MRR = 0.5750

### Average Retrieval Latency

1.8957 seconds per question.

Latency is measured around the retrieval call. It can include model initialization or other first-call overhead.

## 4. Overall Results

| Metric | Result |
|---|---:|
| Recall@5 | 74.00% |
| MRR | 0.5750 |
| Successful retrievals | 37/50 |
| Failed retrievals | 13 |
| Average latency | 1.8957 seconds |

## 5. Per-Question Results

### q01

**Question:** How do I return an HTTP error such as 404 to the client?

**Expected answer:** Raise an HTTPException.

**Expected source:** `tutorial/handling-errors.md`

**Expected evidence:** To return HTTP responses with errors to the client you use `HTTPException`.

**First relevant rank:** 4

**Reciprocal rank:** 0.2500

**Retrieval latency:** 1.8602 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/handling-errors.md#0` | `tutorial/handling-errors.md` | 0.0328 | No |
| 2 | `tutorial/handling-errors.md#2` | `tutorial/handling-errors.md` | 0.0320 | No |
| 3 | `tutorial/response-status-code.md#2` | `tutorial/response-status-code.md` | 0.0318 | No |
| 4 | `tutorial/handling-errors.md#1` | `tutorial/handling-errors.md` | 0.0315 | Yes |
| 5 | `tutorial/frontend.md#2` | `tutorial/frontend.md` | 0.0290 | No |

### q02

**Question:** What package must I install before my endpoint can receive uploaded files?

**Expected answer:** python-multipart.

**Expected source:** `tutorial/request-files.md`

**Expected evidence:** To receive uploaded files, first install [`python-multipart`]

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.5226 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/request-files.md#0` | `tutorial/request-files.md` | 0.0328 | Yes |
| 2 | `tutorial/request-forms-and-files.md#0` | `tutorial/request-forms-and-files.md` | 0.0298 | No |
| 3 | `tutorial/request-files.md#1` | `tutorial/request-files.md` | 0.0290 | No |
| 4 | `tutorial/request-files.md#7` | `tutorial/request-files.md` | 0.0286 | No |
| 5 | `tutorial/request-files.md#5` | `tutorial/request-files.md` | 0.0265 | No |

### q03

**Question:** How can I serve static files such as images from a directory?

**Expected answer:** Use StaticFiles.

**Expected source:** `tutorial/static-files.md`

**Expected evidence:** You can serve static files automatically from a directory using `StaticFiles`.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 3.3715 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/static-files.md#0` | `tutorial/static-files.md` | 0.0328 | Yes |
| 2 | `reference/staticfiles.md#0` | `reference/staticfiles.md` | 0.0318 | No |
| 3 | `how-to/custom-docs-ui-assets.md#8` | `how-to/custom-docs-ui-assets.md` | 0.0310 | No |
| 4 | `how-to/custom-docs-ui-assets.md#0` | `how-to/custom-docs-ui-assets.md` | 0.0303 | No |
| 5 | `how-to/custom-docs-ui-assets.md#6` | `how-to/custom-docs-ui-assets.md` | 0.0302 | No |

### q04

**Question:** Which decorator do I use to create a middleware?

**Expected answer:** @app.middleware("http") on top of a function.

**Expected source:** `tutorial/middleware.md`

**Expected evidence:** To create a middleware you use the decorator `@app.middleware("http")` on top of a function.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.5053 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/middleware.md#1` | `tutorial/middleware.md` | 0.0325 | Yes |
| 2 | `tutorial/middleware.md#3` | `tutorial/middleware.md` | 0.0304 | No |
| 3 | `tutorial/first-steps.md#15` | `tutorial/first-steps.md` | 0.0302 | No |
| 4 | `advanced/middleware.md#1` | `advanced/middleware.md` | 0.0296 | No |
| 5 | `tutorial/middleware.md#0` | `tutorial/middleware.md` | 0.0290 | No |

### q05

**Question:** How do I split path operations across several modules in a bigger application?

**Expected answer:** Use APIRouter in each module.

**Expected source:** `tutorial/bigger-applications.md`

**Expected evidence:** You can create the *path operations* for that module using `APIRouter`.

**Retrieval result:** Failed

**Retrieval latency:** 1.4952 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/dependencies/dependencies-in-path-operation-decorators.md#3` | `tutorial/dependencies/dependencies-in-path-operation-decorators.md` | 0.0318 | No |
| 2 | `tutorial/bigger-applications.md#7` | `tutorial/bigger-applications.md` | 0.0311 | No |
| 3 | `tutorial/dependencies/global-dependencies.md#0` | `tutorial/dependencies/global-dependencies.md` | 0.0310 | No |
| 4 | `tutorial/bigger-applications.md#26` | `tutorial/bigger-applications.md` | 0.0296 | No |
| 5 | `tutorial/bigger-applications.md#22` | `tutorial/bigger-applications.md` | 0.0293 | No |

### q06

**Question:** How can I start the server from inside my Python file so I can use a debugger?

**Expected answer:** Call uvicorn.run(app, host="0.0.0.0", port=8000) under if __name__ == "__main__".

**Expected source:** `tutorial/debugging.md`

**Expected evidence:** uvicorn.run(app, host="0.0.0.0", port=8000)

**First relevant rank:** 4

**Reciprocal rank:** 0.2500

**Retrieval latency:** 1.5949 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/debugging.md#3` | `tutorial/debugging.md` | 0.0328 | No |
| 2 | `deployment/manually.md#4` | `deployment/manually.md` | 0.0288 | No |
| 3 | `alternatives.md#22` | `alternatives.md` | 0.0161 | No |
| 4 | `tutorial/debugging.md#2` | `tutorial/debugging.md` | 0.0159 | Yes |
| 5 | `advanced/advanced-python-types.md#1` | `advanced/advanced-python-types.md` | 0.0159 | No |

### q07

**Question:** How do I require a numeric path parameter to be at least 1?

**Expected answer:** Declare it with ge=1 (greater than or equal).

**Expected source:** `tutorial/path-params-numeric-validations.md`

**Expected evidence:** with `ge=1`, `item_id` will need to be an integer number

**Retrieval result:** Failed

**Retrieval latency:** 2.4145 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/path-params-numeric-validations.md#1` | `tutorial/path-params-numeric-validations.md` | 0.0323 | No |
| 2 | `tutorial/path-params-numeric-validations.md#5` | `tutorial/path-params-numeric-validations.md` | 0.0320 | No |
| 3 | `tutorial/path-params-numeric-validations.md#3` | `tutorial/path-params-numeric-validations.md` | 0.0299 | No |
| 4 | `tutorial/path-params-numeric-validations.md#2` | `tutorial/path-params-numeric-validations.md` | 0.0291 | No |
| 5 | `tutorial/path-params-numeric-validations.md#0` | `tutorial/path-params-numeric-validations.md` | 0.0164 | No |

### q08

**Question:** Which library does the SQL databases tutorial use, and what is it built on?

**Expected answer:** SQLModel, built on SQLAlchemy and Pydantic.

**Expected source:** `tutorial/sql-databases.md`

**Expected evidence:** **SQLModel** is built on top of [SQLAlchemy](https://www.sqlalchemy.org/) and Pydantic.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4192 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/sql-databases.md#0` | `tutorial/sql-databases.md` | 0.0325 | Yes |
| 2 | `tutorial/sql-databases.md#21` | `tutorial/sql-databases.md` | 0.0320 | No |
| 3 | `how-to/testing-database.md#0` | `how-to/testing-database.md` | 0.0312 | No |
| 4 | `tutorial/sql-databases.md#1` | `tutorial/sql-databases.md` | 0.0309 | No |
| 5 | `release-notes.md#610` | `release-notes.md` | 0.0295 | No |

### q09

**Question:** Which class handles OAuth2 password flow with a bearer token?

**Expected answer:** OAuth2PasswordBearer.

**Expected source:** `tutorial/security/first-steps.md`

**Expected evidence:** We do that using the `OAuth2PasswordBearer` class.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4302 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/first-steps.md#6` | `tutorial/security/first-steps.md` | 0.0325 | Yes |
| 2 | `tutorial/security/simple-oauth2.md#10` | `tutorial/security/simple-oauth2.md` | 0.0318 | No |
| 3 | `tutorial/security/first-steps.md#4` | `tutorial/security/first-steps.md` | 0.0313 | No |
| 4 | `tutorial/security/simple-oauth2.md#3` | `tutorial/security/simple-oauth2.md` | 0.0303 | No |
| 5 | `tutorial/security/simple-oauth2.md#4` | `tutorial/security/simple-oauth2.md` | 0.0292 | No |

### q10

**Question:** Where can I see the raw OpenAPI schema my app generates?

**Expected answer:** At /openapi.json, for example http://127.0.0.1:8000/openapi.json.

**Expected source:** `tutorial/first-steps.md`

**Expected evidence:** You can see it directly at: [http://127.0.0.1:8000/openapi.json]

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4605 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/first-steps.md#7` | `tutorial/first-steps.md` | 0.0315 | Yes |
| 2 | `how-to/extending-openapi.md#1` | `how-to/extending-openapi.md` | 0.0312 | No |
| 3 | `advanced/path-operation-advanced-configuration.md#4` | `advanced/path-operation-advanced-configuration.md` | 0.0308 | No |
| 4 | `how-to/extending-openapi.md#0` | `how-to/extending-openapi.md` | 0.0304 | No |
| 5 | `tutorial/first-steps.md#4` | `tutorial/first-steps.md` | 0.0296 | No |

### q11

**Question:** What is the URL of the alternative documentation page?

**Expected answer:** /redoc, served by ReDoc.

**Expected source:** `tutorial/first-steps.md`

**Expected evidence:** And now, go to [http://127.0.0.1:8000/redoc]

**First relevant rank:** 4

**Reciprocal rank:** 0.2500

**Retrieval latency:** 1.7909 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/path-params.md#5` | `tutorial/path-params.md` | 0.0313 | No |
| 2 | `tutorial/security/index.md#4` | `tutorial/security/index.md` | 0.0272 | No |
| 3 | `tutorial/metadata.md#3` | `tutorial/metadata.md` | 0.0265 | No |
| 4 | `tutorial/first-steps.md#4` | `tutorial/first-steps.md` | 0.0250 | Yes |
| 5 | `tutorial/metadata.md#8` | `tutorial/metadata.md` | 0.0164 | No |

### q12

**Question:** How do I convert a Pydantic model into JSON-compatible data, for example to store it in a database?

**Expected answer:** Use the jsonable_encoder() function.

**Expected source:** `tutorial/encoder.md`

**Expected evidence:** provides a `jsonable_encoder()` function

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 6.9114 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/encoder.md#1` | `tutorial/encoder.md` | 0.0318 | No |
| 2 | `tutorial/encoder.md#0` | `tutorial/encoder.md` | 0.0315 | Yes |
| 3 | `tutorial/schema-extra-example.md#1` | `tutorial/schema-extra-example.md` | 0.0300 | No |
| 4 | `advanced/response-directly.md#2` | `advanced/response-directly.md` | 0.0299 | No |
| 5 | `tutorial/testing.md#6` | `tutorial/testing.md` | 0.0282 | No |

### q13

**Question:** Do I set the response status_code on the decorator or on the function?

**Expected answer:** On the decorator, for example @app.post(..., status_code=201).

**Expected source:** `tutorial/response-status-code.md`

**Expected evidence:** Notice that `status_code` is a parameter of the "decorator" method

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.2095 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/response-status-code.md#0` | `tutorial/response-status-code.md` | 0.0328 | Yes |
| 2 | `advanced/response-change-status-code.md#1` | `advanced/response-change-status-code.md` | 0.0315 | No |
| 3 | `advanced/custom-response.md#9` | `advanced/custom-response.md` | 0.0311 | No |
| 4 | `tutorial/response-model.md#2` | `tutorial/response-model.md` | 0.0292 | No |
| 5 | `tutorial/path-operation-configuration.md#0` | `tutorial/path-operation-configuration.md` | 0.0285 | No |

### q14

**Question:** What do I need to install to use TestClient?

**Expected answer:** httpx.

**Expected source:** `tutorial/testing.md`

**Expected evidence:** To use `TestClient`, first install [`httpx`]

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.8386 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/testing.md#1` | `tutorial/testing.md` | 0.0318 | Yes |
| 2 | `release-notes.md#418` | `release-notes.md` | 0.0318 | No |
| 3 | `advanced/testing-websockets.md#0` | `advanced/testing-websockets.md` | 0.0315 | No |
| 4 | `reference/testclient.md#0` | `reference/testclient.md` | 0.0300 | No |
| 5 | `tutorial/testing.md#6` | `tutorial/testing.md` | 0.0263 | No |

### q15

**Question:** How do I run some work after the response has been sent, such as sending an email?

**Expected answer:** Add a BackgroundTasks parameter to the path operation function and add tasks to it.

**Expected source:** `tutorial/background-tasks.md`

**Expected evidence:** First, import `BackgroundTasks` and define a parameter in your *path operation function*

**First relevant rank:** 4

**Reciprocal rank:** 0.2500

**Retrieval latency:** 1.5046 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/background-tasks.md#0` | `tutorial/background-tasks.md` | 0.0328 | No |
| 2 | `tutorial/background-tasks.md#3` | `tutorial/background-tasks.md` | 0.0303 | No |
| 3 | `tutorial/server-sent-events.md#7` | `tutorial/server-sent-events.md` | 0.0292 | No |
| 4 | `tutorial/background-tasks.md#1` | `tutorial/background-tasks.md` | 0.0291 | Yes |
| 5 | `tutorial/middleware.md#0` | `tutorial/middleware.md` | 0.0290 | No |

### q16

**Question:** Can I set allow_origins to ['*'] when allow_credentials is True?

**Expected answer:** No; with credentials allowed, origins, methods and headers must be listed explicitly.

**Expected source:** `tutorial/cors.md`

**Expected evidence:** None of `allow_origins`, `allow_methods` and `allow_headers` can be set to `['*']` if `allow_credentials` is set to `True`.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4983 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/cors.md#5` | `tutorial/cors.md` | 0.0323 | Yes |
| 2 | `tutorial/cors.md#4` | `tutorial/cors.md` | 0.0323 | Yes |
| 3 | `advanced/middleware.md#3` | `advanced/middleware.md` | 0.0294 | No |
| 4 | `tutorial/cors.md#2` | `tutorial/cors.md` | 0.0164 | No |
| 5 | `advanced/opentelemetry.md#10` | `advanced/opentelemetry.md` | 0.0159 | No |

### q17

**Question:** How do I limit a query parameter to at most 50 characters?

**Expected answer:** Use Query(max_length=50) inside Annotated.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** set the parameter `max_length` to `50`

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.8329 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 0.0328 | Yes |
| 2 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.0323 | No |
| 3 | `tutorial/query-params.md#0` | `tutorial/query-params.md` | 0.0310 | No |
| 4 | `tutorial/query-params-str-validations.md#5` | `tutorial/query-params-str-validations.md` | 0.0299 | No |
| 5 | `tutorial/query-params-str-validations.md#1` | `tutorial/query-params-str-validations.md` | 0.0297 | No |

### q18

**Question:** What command runs my app in development mode if I give it a file path?

**Expected answer:** fastapi dev main.py (the CLI guesses the app object).

**Expected source:** `tutorial/first-steps.md`

**Expected evidence:** pass the file path to the `fastapi dev` command

**Retrieval result:** Failed

**Retrieval latency:** 1.4448 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/frontend.md#5` | `tutorial/frontend.md` | 0.0311 | No |
| 2 | `index.md#10` | `index.md` | 0.0294 | No |
| 3 | `tutorial/frontend.md#4` | `tutorial/frontend.md` | 0.0282 | No |
| 4 | `fastapi-cli.md#5` | `fastapi-cli.md` | 0.0282 | No |
| 5 | `tutorial/frontend.md#1` | `tutorial/frontend.md` | 0.0164 | No |

### q19

**Question:** How do I declare a dependency in a path operation function?

**Expected answer:** Use Depends with a new parameter.

**Expected source:** `tutorial/dependencies/index.md`

**Expected evidence:** use `Depends` with a new parameter

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 1.4678 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/dependencies/dependencies-in-path-operation-decorators.md#0` | `tutorial/dependencies/dependencies-in-path-operation-decorators.md` | 0.0318 | No |
| 2 | `tutorial/dependencies/index.md#3` | `tutorial/dependencies/index.md` | 0.0313 | Yes |
| 3 | `tutorial/dependencies/index.md#4` | `tutorial/dependencies/index.md` | 0.0301 | No |
| 4 | `advanced/advanced-dependencies.md#1` | `advanced/advanced-dependencies.md` | 0.0292 | No |
| 5 | `tutorial/dependencies/classes-as-dependencies.md#0` | `tutorial/dependencies/classes-as-dependencies.md` | 0.0288 | No |

### q20

**Question:** Where are the interactive API docs when running locally?

**Expected answer:** http://127.0.0.1:8000/docs

**Expected source:** `tutorial/first-steps.md`

**Expected evidence:** Now go to [http://127.0.0.1:8000/docs]

**First relevant rank:** 3

**Reciprocal rank:** 0.3333

**Retrieval latency:** 1.5210 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `features.md#1` | `features.md` | 0.0315 | No |
| 2 | `index.md#12` | `index.md` | 0.0313 | No |
| 3 | `tutorial/first-steps.md#3` | `tutorial/first-steps.md` | 0.0303 | Yes |
| 4 | `tutorial/path-params.md#4` | `tutorial/path-params.md` | 0.0293 | No |
| 5 | `advanced/openapi-callbacks.md#4` | `advanced/openapi-callbacks.md` | 0.0284 | No |

### q26

**Question:** What should the token endpoint return?

**Expected answer:** A JSON object.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** The response of the `token` endpoint must be a JSON object.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4814 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/simple-oauth2.md#10` | `tutorial/security/simple-oauth2.md` | 0.0328 | Yes |
| 2 | `advanced/security/oauth2-scopes.md#5` | `advanced/security/oauth2-scopes.md` | 0.0323 | No |
| 3 | `tutorial/security/first-steps.md#7` | `tutorial/security/first-steps.md` | 0.0315 | No |
| 4 | `tutorial/security/first-steps.md#5` | `tutorial/security/first-steps.md` | 0.0308 | No |
| 5 | `tutorial/security/first-steps.md#4` | `tutorial/security/first-steps.md` | 0.0272 | No |

### q27

**Question:** What should the token_type be when using Bearer tokens?

**Expected answer:** The token type should be bearer.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** In our case, as we are using "Bearer" tokens, the token type should be "`bearer`".

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.3542 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/simple-oauth2.md#10` | `tutorial/security/simple-oauth2.md` | 0.0328 | Yes |
| 2 | `tutorial/security/oauth2-jwt.md#11` | `tutorial/security/oauth2-jwt.md` | 0.0308 | No |
| 3 | `tutorial/security/oauth2-jwt.md#1` | `tutorial/security/oauth2-jwt.md` | 0.0306 | No |
| 4 | `tutorial/security/simple-oauth2.md#11` | `tutorial/security/simple-oauth2.md` | 0.0304 | No |
| 5 | `tutorial/security/oauth2-jwt.md#10` | `tutorial/security/oauth2-jwt.md` | 0.0275 | No |

### q28

**Question:** Which field should contain the access token in the token response?

**Expected answer:** The access_token field should contain a string with the access token.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** And it should have an `access_token`, with a string containing our access token.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4776 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/simple-oauth2.md#10` | `tutorial/security/simple-oauth2.md` | 0.0328 | Yes |
| 2 | `tutorial/security/first-steps.md#7` | `tutorial/security/first-steps.md` | 0.0313 | No |
| 3 | `advanced/security/oauth2-scopes.md#5` | `advanced/security/oauth2-scopes.md` | 0.0312 | No |
| 4 | `tutorial/security/oauth2-jwt.md#1` | `tutorial/security/oauth2-jwt.md` | 0.0289 | No |
| 5 | `tutorial/security/oauth2-jwt.md#11` | `tutorial/security/oauth2-jwt.md` | 0.0289 | No |

### q29

**Question:** Why should an application avoid storing plaintext passwords?

**Expected answer:** It should use password hashing instead of storing plaintext passwords.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** You should never save plaintext passwords, so, we'll use the (fake) password hashing system.

**First relevant rank:** 4

**Reciprocal rank:** 0.2500

**Retrieval latency:** 1.5118 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/simple-oauth2.md#8` | `tutorial/security/simple-oauth2.md` | 0.0328 | No |
| 2 | `tutorial/security/oauth2-jwt.md#4` | `tutorial/security/oauth2-jwt.md` | 0.0323 | No |
| 3 | `tutorial/security/oauth2-jwt.md#6` | `tutorial/security/oauth2-jwt.md` | 0.0301 | No |
| 4 | `tutorial/security/simple-oauth2.md#6` | `tutorial/security/simple-oauth2.md` | 0.0296 | Yes |
| 5 | `tutorial/response-model.md#5` | `tutorial/response-model.md` | 0.0294 | No |

### q30

**Question:** What does an attacker obtain if a database containing hashed passwords is stolen?

**Expected answer:** The attacker gets password hashes instead of plaintext passwords.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** If your database is stolen, the thief won't have your users' plaintext passwords, only the hashes.

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 2.5682 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/oauth2-jwt.md#7` | `tutorial/security/oauth2-jwt.md` | 0.0323 | No |
| 2 | `tutorial/security/simple-oauth2.md#8` | `tutorial/security/simple-oauth2.md` | 0.0320 | Yes |
| 3 | `tutorial/security/oauth2-jwt.md#4` | `tutorial/security/oauth2-jwt.md` | 0.0318 | No |
| 4 | `tutorial/extra-models.md#0` | `tutorial/extra-models.md` | 0.0315 | No |
| 5 | `tutorial/security/oauth2-jwt.md#6` | `tutorial/security/oauth2-jwt.md` | 0.0306 | No |

### q31

**Question:** What does FastAPI do with the output data when a response_model is declared?

**Expected answer:** FastAPI converts and filters the output data to match the response_model type declaration.

**Expected source:** `tutorial/response-model.md`

**Expected evidence:** FastAPI will use this `response_model` to do all the data documentation, validation, etc. and also to convert and filter the output data to its type declaration.

**Retrieval result:** Failed

**Retrieval latency:** 3.1618 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/response-model.md#4` | `tutorial/response-model.md` | 0.0306 | No |
| 2 | `tutorial/response-model.md#3` | `tutorial/response-model.md` | 0.0304 | No |
| 3 | `advanced/response-headers.md#0` | `advanced/response-headers.md` | 0.0289 | No |
| 4 | `advanced/custom-response.md#1` | `advanced/custom-response.md` | 0.0288 | No |
| 5 | `advanced/dataclasses.md#3` | `advanced/dataclasses.md` | 0.0278 | No |

### q32

**Question:** How does FastAPI identify a function parameter as a query parameter?

**Expected answer:** Function parameters that are not part of the path parameters are automatically interpreted as query parameters.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** When you declare other function parameters that are not part of the path parameters, they are automatically interpreted as "query" parameters.

**Retrieval result:** Failed

**Retrieval latency:** 3.5246 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/body.md#6` | `tutorial/body.md` | 0.0320 | No |
| 2 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.0318 | No |
| 3 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.0310 | No |
| 4 | `tutorial/query-param-models.md#1` | `tutorial/query-param-models.md` | 0.0264 | No |
| 5 | `tutorial/query-params-str-validations.md#7` | `tutorial/query-params-str-validations.md` | 0.0255 | No |

### q33

**Question:** What happens when a query parameter has a default value in FastAPI?

**Expected answer:** The query parameter becomes optional, and FastAPI uses the default value when the parameter is not provided in the URL.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** As query parameters are not a fixed part of a path, they can be optional and can have default values.

**Retrieval result:** Failed

**Retrieval latency:** 2.9737 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#7` | `tutorial/query-params-str-validations.md` | 0.0318 | No |
| 2 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.0313 | No |
| 3 | `tutorial/body.md#6` | `tutorial/body.md` | 0.0306 | No |
| 4 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 0.0303 | No |
| 5 | `tutorial/query-params-str-validations.md#5` | `tutorial/query-params-str-validations.md` | 0.0294 | No |

### q34

**Question:** What does FastAPI do when a request arrives and a dependency is declared using Depends?

**Expected answer:** FastAPI calls the dependency function with the correct parameters, gets its result, and assigns that result to the corresponding parameter in the path operation function.

**Expected source:** `tutorial/dependencies/index.md`

**Expected evidence:** Whenever a new request arrives, FastAPI will take care of: Calling your dependency ("dependable") function with the correct parameters. Get the result from your function. Assign that result to the parameter in your path operation function.

**Retrieval result:** Failed

**Retrieval latency:** 2.2565 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/dependencies/index.md#3` | `tutorial/dependencies/index.md` | 0.0323 | No |
| 2 | `tutorial/dependencies/dependencies-with-yield.md#9` | `tutorial/dependencies/dependencies-with-yield.md` | 0.0307 | No |
| 3 | `release-notes.md#583` | `release-notes.md` | 0.0296 | No |
| 4 | `tutorial/dependencies/sub-dependencies.md#3` | `tutorial/dependencies/sub-dependencies.md` | 0.0290 | No |
| 5 | `tutorial/dependencies/classes-as-dependencies.md#8` | `tutorial/dependencies/classes-as-dependencies.md` | 0.0284 | No |

### q35

**Question:** Why can a path parameter declared with Path not have a default value?

**Expected answer:** A path parameter is always required because it must be part of the URL path.

**Expected source:** `tutorial/path-params-numeric-validations.md`

**Expected evidence:** A path parameter is always required because it has to be part of the URL path. Adding `None` to its type does not make it optional. A parameter declared with `Path` cannot have a default value.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4759 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/path-params-numeric-validations.md#1` | `tutorial/path-params-numeric-validations.md` | 0.0325 | Yes |
| 2 | `tutorial/path-params.md#7` | `tutorial/path-params.md` | 0.0315 | No |
| 3 | `tutorial/path-params-numeric-validations.md#2` | `tutorial/path-params-numeric-validations.md` | 0.0308 | No |
| 4 | `tutorial/dependencies/dependencies-in-path-operation-decorators.md#0` | `tutorial/dependencies/dependencies-in-path-operation-decorators.md` | 0.0285 | No |
| 5 | `tutorial/query-params.md#4` | `tutorial/query-params.md` | 0.0281 | No |

### q36

**Question:** What happens when an invalid boolean value is provided for a boolean query parameter?

**Expected answer:** FastAPI returns a 422 validation error when the value is empty or unrecognized.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** An empty value (`?short=`) or an unrecognized value (for example, `?short=maybe`) produces a `422` validation error.

**Retrieval result:** Failed

**Retrieval latency:** 1.5035 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#11` | `tutorial/query-params-str-validations.md` | 0.0306 | No |
| 2 | `release-notes.md#33` | `release-notes.md` | 0.0293 | No |
| 3 | `tutorial/query-params-str-validations.md#12` | `tutorial/query-params-str-validations.md` | 0.0290 | No |
| 4 | `tutorial/query-params-str-validations.md#7` | `tutorial/query-params-str-validations.md` | 0.0290 | No |
| 5 | `tutorial/query-params-str-validations.md#17` | `tutorial/query-params-str-validations.md` | 0.0290 | No |

### q37

**Question:** How does FastAPI convert a query parameter declared with a Python type annotation?

**Expected answer:** FastAPI converts the incoming string value to the declared Python type and validates it.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** But when you declare them with Python types (in the example above, as `int`), they are converted to that type and validated against it.

**Retrieval result:** Failed

**Retrieval latency:** 1.5595 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#2` | `tutorial/query-params-str-validations.md` | 0.0325 | No |
| 2 | `tutorial/body.md#6` | `tutorial/body.md` | 0.0284 | No |
| 3 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.0284 | No |
| 4 | `python-types.md#16` | `python-types.md` | 0.0280 | No |
| 5 | `tutorial/path-params-numeric-validations.md#1` | `tutorial/path-params-numeric-validations.md` | 0.0164 | No |

### q38

**Question:** How can you make a query parameter optional without assigning it a specific value?

**Expected answer:** Set its default value to None.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** The same way, you can declare optional query parameters, by setting their default to `None`:

**Retrieval result:** Failed

**Retrieval latency:** 1.5549 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params.md#4` | `tutorial/query-params.md` | 0.0315 | No |
| 2 | `tutorial/query-params-str-validations.md#12` | `tutorial/query-params-str-validations.md` | 0.0308 | No |
| 3 | `tutorial/query-params-str-validations.md#10` | `tutorial/query-params-str-validations.md` | 0.0304 | No |
| 4 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 0.0304 | No |
| 5 | `tutorial/path-params-numeric-validations.md#1` | `tutorial/path-params-numeric-validations.md` | 0.0297 | No |

### q39

**Question:** How can you make a query parameter required in FastAPI?

**Expected answer:** Do not declare a default value for the query parameter.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** But when you want to make a query parameter required, you can just not declare any default value:

**Retrieval result:** Failed

**Retrieval latency:** 1.5795 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.0301 | No |
| 2 | `tutorial/body.md#6` | `tutorial/body.md` | 0.0301 | No |
| 3 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 0.0298 | No |
| 4 | `release-notes.md#452` | `release-notes.md` | 0.0291 | No |
| 5 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 0.0275 | No |

### q40

**Question:** What happens when a path parameter declared as an integer receives a non-integer string?

**Expected answer:** FastAPI returns a validation error because the supplied value cannot be parsed as an integer.

**Expected source:** `tutorial/path-params.md`

**Expected evidence:** because the path parameter `item_id` had a value of `"foo"`, which is not an `int`.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.8974 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/path-params.md#3` | `tutorial/path-params.md` | 0.0306 | Yes |
| 2 | `tutorial/path-params.md#8` | `tutorial/path-params.md` | 0.0301 | No |
| 3 | `tutorial/path-params-numeric-validations.md#1` | `tutorial/path-params-numeric-validations.md` | 0.0280 | No |
| 4 | `tutorial/query-params.md#0` | `tutorial/query-params.md` | 0.0164 | No |
| 5 | `tutorial/handling-errors.md#5` | `tutorial/handling-errors.md` | 0.0164 | No |

### q41

**Question:** How can you prevent clients from sending extra query parameters in FastAPI?

**Expected answer:** Use Pydantic model configuration with extra set to forbid.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** You can use Pydantic's model configuration to `forbid` any `extra` fields:

**First relevant rank:** 3

**Reciprocal rank:** 0.3333

**Retrieval latency:** 1.6894 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 0.0299 | No |
| 2 | `tutorial/body-multiple-params.md#0` | `tutorial/body-multiple-params.md` | 0.0299 | No |
| 3 | `tutorial/query-param-models.md#2` | `tutorial/query-param-models.md` | 0.0293 | Yes |
| 4 | `release-notes.md#259` | `release-notes.md` | 0.0278 | No |
| 5 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.0164 | No |

### q42

**Question:** What happens when a client sends an extra query parameter that is forbidden?

**Expected answer:** FastAPI returns an error response indicating that the extra query parameter is not allowed.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** If a client tries to send some **extra** data in the **query parameters**, they will receive an **error** response.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4862 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#2` | `tutorial/query-param-models.md` | 0.0325 | Yes |
| 2 | `tutorial/query-params-str-validations.md#12` | `tutorial/query-params-str-validations.md` | 0.0312 | No |
| 3 | `tutorial/query-param-models.md#3` | `tutorial/query-param-models.md` | 0.0290 | No |
| 4 | `tutorial/query-params.md#4` | `tutorial/query-params.md` | 0.0274 | No |
| 5 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 0.0270 | No |

### q43

**Question:** Can multiple query parameter models be declared in a FastAPI endpoint?

**Expected answer:** Yes, multiple query parameter models can be declared and combined with individual query parameters or dependencies.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** You can declare multiple query parameter models, and combine them with individual query parameters or dependencies.

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 1.6902 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 0.0323 | No |
| 2 | `tutorial/query-param-models.md#3` | `tutorial/query-param-models.md` | 0.0315 | Yes |
| 3 | `tutorial/header-param-models.md#5` | `tutorial/header-param-models.md` | 0.0315 | No |
| 4 | `tutorial/query-param-models.md#1` | `tutorial/query-param-models.md` | 0.0304 | No |
| 5 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 0.0304 | No |

### q44

**Question:** How are query parameters handled when multiple parameter models are combined?

**Expected answer:** The request parameters remain at the same level, and each model validates its parameters independently.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** The request parameters stay at the same level.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4239 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#3` | `tutorial/query-param-models.md` | 0.0328 | Yes |
| 2 | `tutorial/header-param-models.md#4` | `tutorial/header-param-models.md` | 0.0320 | No |
| 3 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 0.0318 | No |
| 4 | `tutorial/cookie-param-models.md#5` | `tutorial/cookie-param-models.md` | 0.0315 | No |
| 5 | `tutorial/query-params-str-validations.md#13` | `tutorial/query-params-str-validations.md` | 0.0299 | No |

### q45

**Question:** What happens when two query parameter models share the same parameter name or alias?

**Expected answer:** Each model validates that request parameter independently.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** If models share a parameter name or alias, each model validates that request parameter independently.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.5134 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#3` | `tutorial/query-param-models.md` | 0.0328 | Yes |
| 2 | `tutorial/query-params-str-validations.md#17` | `tutorial/query-params-str-validations.md` | 0.0320 | No |
| 3 | `tutorial/header-param-models.md#4` | `tutorial/header-param-models.md` | 0.0313 | No |
| 4 | `tutorial/dependencies/classes-as-dependencies.md#3` | `tutorial/dependencies/classes-as-dependencies.md` | 0.0280 | No |
| 5 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 0.0280 | No |

### q46

**Question:** How can you make a query parameter model optional in FastAPI?

**Expected answer:** Declare the model with | None and provide a default value of None.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** Declare a query parameter model with `| None` and a default of `None` to make the group optional.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.6634 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 0.0325 | Yes |
| 2 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.0315 | No |
| 3 | `tutorial/header-param-models.md#5` | `tutorial/header-param-models.md` | 0.0315 | No |
| 4 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 0.0302 | No |
| 5 | `tutorial/query-param-models.md#1` | `tutorial/query-param-models.md` | 0.0296 | No |

### q47

**Question:** What happens if only one field of an optional date range query parameter model is provided?

**Expected answer:** FastAPI validates the model and requires both fields if either field is provided.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** If either is sent, FastAPI validates the model and requires both fields.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4167 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 0.0320 | Yes |
| 2 | `tutorial/header-param-models.md#5` | `tutorial/header-param-models.md` | 0.0303 | No |
| 3 | `tutorial/request-form-models.md#4` | `tutorial/request-form-models.md` | 0.0296 | No |
| 4 | `tutorial/query-param-models.md#3` | `tutorial/query-param-models.md` | 0.0290 | No |
| 5 | `tutorial/query-params.md#4` | `tutorial/query-params.md` | 0.0285 | No |

### q48

**Question:** Why does FastAPI consider a query parameter optional when its default value is None?

**Expected answer:** The default value None tells FastAPI that the parameter is not required.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** FastAPI will know that the value of `q` is not required because of the default value `= None`.

**Retrieval result:** Failed

**Retrieval latency:** 1.4403 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.0320 | No |
| 2 | `tutorial/query-params-str-validations.md#12` | `tutorial/query-params-str-validations.md` | 0.0311 | No |
| 3 | `tutorial/query-params-str-validations.md#10` | `tutorial/query-params-str-validations.md` | 0.0299 | No |
| 4 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 0.0294 | No |
| 5 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.0294 | No |

### q49

**Question:** Which Python imports are needed to add additional query parameter validation using Annotated?

**Expected answer:** Import Query from fastapi and Annotated from typing.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** * `Query` from `fastapi`
* `Annotated` from `typing`

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.5753 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#1` | `tutorial/query-params-str-validations.md` | 0.0313 | Yes |
| 2 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 0.0305 | No |
| 3 | `tutorial/query-params-str-validations.md#7` | `tutorial/query-params-str-validations.md` | 0.0300 | No |
| 4 | `tutorial/query-params-str-validations.md#11` | `tutorial/query-params-str-validations.md` | 0.0299 | No |
| 5 | `tutorial/query-params-str-validations.md#6` | `tutorial/query-params-str-validations.md` | 0.0296 | No |

### q50

**Question:** How can you restrict an optional query parameter to a maximum length of 50 characters?

**Expected answer:** Use Annotated with Query(max_length=50) and give the parameter a default value of None.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** add `Query` inside of `Annotated`, and set the parameter `max_length` to `50`:

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4478 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 0.0328 | Yes |
| 2 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.0310 | No |
| 3 | `tutorial/query-params-str-validations.md#10` | `tutorial/query-params-str-validations.md` | 0.0304 | No |
| 4 | `tutorial/query-params-str-validations.md#1` | `tutorial/query-params-str-validations.md` | 0.0296 | No |
| 5 | `tutorial/query-param-models.md#2` | `tutorial/query-param-models.md` | 0.0293 | No |

### q51

**Question:** What are the benefits of using Annotated for FastAPI query parameter validation?

**Expected answer:** It provides validation, clear error messages, and documents the parameter in the OpenAPI schema.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** * **Validate** the data making sure that the max length is 50 characters
* Show a **clear error** for the client when the data is not valid
* **Document** the parameter in the OpenAPI schema

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4568 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 0.0328 | Yes |
| 2 | `tutorial/query-params-str-validations.md#7` | `tutorial/query-params-str-validations.md` | 0.0320 | No |
| 3 | `tutorial/query-params-str-validations.md#1` | `tutorial/query-params-str-validations.md` | 0.0315 | No |
| 4 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.0313 | No |
| 5 | `tutorial/query-params-str-validations.md#2` | `tutorial/query-params-str-validations.md` | 0.0308 | No |

### q52

**Question:** How do you declare a query parameter that accepts multiple values in FastAPI?

**Expected answer:** Use Query explicitly and declare the parameter with a list type, such as list[str].

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** When you define a query parameter explicitly with `Query` you can also declare it to receive a list of values

**Retrieval result:** Failed

**Retrieval latency:** 1.5111 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#15` | `tutorial/query-params-str-validations.md` | 0.0318 | No |
| 2 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 0.0308 | No |
| 3 | `tutorial/body-multiple-params.md#0` | `tutorial/body-multiple-params.md` | 0.0306 | No |
| 4 | `tutorial/body-multiple-params.md#3` | `tutorial/body-multiple-params.md` | 0.0298 | No |
| 5 | `tutorial/query-param-models.md#1` | `tutorial/query-param-models.md` | 0.0284 | No |

### q53

**Question:** What is the difference between using list and list[int] as a query parameter type?

**Expected answer:** list[int] validates that the list contains integers, whereas list alone does not validate the contents.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** But `list` alone wouldn't.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.5308 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#15` | `tutorial/query-params-str-validations.md` | 0.0323 | Yes |
| 2 | `tutorial/body-nested-models.md#1` | `tutorial/body-nested-models.md` | 0.0315 | No |
| 3 | `tutorial/query-params-str-validations.md#13` | `tutorial/query-params-str-validations.md` | 0.0311 | No |
| 4 | `python-types.md#8` | `python-types.md` | 0.0308 | No |
| 5 | `tutorial/query-params-str-validations.md#14` | `tutorial/query-params-str-validations.md` | 0.0287 | No |

### q54

**Question:** How can you mark a query parameter as deprecated in FastAPI?

**Expected answer:** Pass deprecated=True to Query.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** Then pass the parameter `deprecated=True` to `Query`:

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 1.4847 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.0320 | No |
| 2 | `tutorial/query-params-str-validations.md#18` | `tutorial/query-params-str-validations.md` | 0.0295 | Yes |
| 3 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 0.0272 | No |
| 4 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.0164 | No |
| 5 | `tutorial/path-operation-configuration.md#4` | `tutorial/path-operation-configuration.md` | 0.0164 | No |

### q55

**Question:** Can FastAPI query parameters contain an explicit null value like JSON request bodies?

**Expected answer:** No. Query parameters are received as strings, so values such as None or null are sent as strings. JSON request bodies can contain an explicit null value.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** JSON request bodies, unlike query parameters, can contain an explicit `null` value.

**First relevant rank:** 3

**Reciprocal rank:** 0.3333

**Retrieval latency:** 1.4833 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `release-notes.md#30` | `release-notes.md` | 0.0325 | No |
| 2 | `tutorial/body.md#6` | `tutorial/body.md` | 0.0313 | No |
| 3 | `tutorial/query-params-str-validations.md#12` | `tutorial/query-params-str-validations.md` | 0.0299 | Yes |
| 4 | `tutorial/body-multiple-params.md#3` | `tutorial/body-multiple-params.md` | 0.0295 | No |
| 5 | `release-notes.md#494` | `release-notes.md` | 0.0295 | No |

## 6. Retrieval Failure Analysis

13 answerable questions did not retrieve a relevant chunk in the top 5.

### q05

**Question:** How do I split path operations across several modules in a bigger application?

**Expected source:** `tutorial/bigger-applications.md`

**Retrieved sources:**

- `tutorial/dependencies/dependencies-in-path-operation-decorators.md` (tutorial/dependencies/dependencies-in-path-operation-decorators.md#3, score: 0.0318)
- `tutorial/bigger-applications.md` (tutorial/bigger-applications.md#7, score: 0.0311)
- `tutorial/dependencies/global-dependencies.md` (tutorial/dependencies/global-dependencies.md#0, score: 0.0310)
- `tutorial/bigger-applications.md` (tutorial/bigger-applications.md#26, score: 0.0296)
- `tutorial/bigger-applications.md` (tutorial/bigger-applications.md#22, score: 0.0293)

### q07

**Question:** How do I require a numeric path parameter to be at least 1?

**Expected source:** `tutorial/path-params-numeric-validations.md`

**Retrieved sources:**

- `tutorial/path-params-numeric-validations.md` (tutorial/path-params-numeric-validations.md#1, score: 0.0323)
- `tutorial/path-params-numeric-validations.md` (tutorial/path-params-numeric-validations.md#5, score: 0.0320)
- `tutorial/path-params-numeric-validations.md` (tutorial/path-params-numeric-validations.md#3, score: 0.0299)
- `tutorial/path-params-numeric-validations.md` (tutorial/path-params-numeric-validations.md#2, score: 0.0291)
- `tutorial/path-params-numeric-validations.md` (tutorial/path-params-numeric-validations.md#0, score: 0.0164)

### q18

**Question:** What command runs my app in development mode if I give it a file path?

**Expected source:** `tutorial/first-steps.md`

**Retrieved sources:**

- `tutorial/frontend.md` (tutorial/frontend.md#5, score: 0.0311)
- `index.md` (index.md#10, score: 0.0294)
- `tutorial/frontend.md` (tutorial/frontend.md#4, score: 0.0282)
- `fastapi-cli.md` (fastapi-cli.md#5, score: 0.0282)
- `tutorial/frontend.md` (tutorial/frontend.md#1, score: 0.0164)

### q31

**Question:** What does FastAPI do with the output data when a response_model is declared?

**Expected source:** `tutorial/response-model.md`

**Retrieved sources:**

- `tutorial/response-model.md` (tutorial/response-model.md#4, score: 0.0306)
- `tutorial/response-model.md` (tutorial/response-model.md#3, score: 0.0304)
- `advanced/response-headers.md` (advanced/response-headers.md#0, score: 0.0289)
- `advanced/custom-response.md` (advanced/custom-response.md#1, score: 0.0288)
- `advanced/dataclasses.md` (advanced/dataclasses.md#3, score: 0.0278)

### q32

**Question:** How does FastAPI identify a function parameter as a query parameter?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/body.md` (tutorial/body.md#6, score: 0.0320)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#4, score: 0.0318)
- `tutorial/query-params.md` (tutorial/query-params.md#2, score: 0.0310)
- `tutorial/query-param-models.md` (tutorial/query-param-models.md#1, score: 0.0264)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#7, score: 0.0255)

### q33

**Question:** What happens when a query parameter has a default value in FastAPI?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#7, score: 0.0318)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#4, score: 0.0313)
- `tutorial/body.md` (tutorial/body.md#6, score: 0.0306)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#3, score: 0.0303)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#5, score: 0.0294)

### q34

**Question:** What does FastAPI do when a request arrives and a dependency is declared using Depends?

**Expected source:** `tutorial/dependencies/index.md`

**Retrieved sources:**

- `tutorial/dependencies/index.md` (tutorial/dependencies/index.md#3, score: 0.0323)
- `tutorial/dependencies/dependencies-with-yield.md` (tutorial/dependencies/dependencies-with-yield.md#9, score: 0.0307)
- `release-notes.md` (release-notes.md#583, score: 0.0296)
- `tutorial/dependencies/sub-dependencies.md` (tutorial/dependencies/sub-dependencies.md#3, score: 0.0290)
- `tutorial/dependencies/classes-as-dependencies.md` (tutorial/dependencies/classes-as-dependencies.md#8, score: 0.0284)

### q36

**Question:** What happens when an invalid boolean value is provided for a boolean query parameter?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#11, score: 0.0306)
- `release-notes.md` (release-notes.md#33, score: 0.0293)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#12, score: 0.0290)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#7, score: 0.0290)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#17, score: 0.0290)

### q37

**Question:** How does FastAPI convert a query parameter declared with a Python type annotation?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#2, score: 0.0325)
- `tutorial/body.md` (tutorial/body.md#6, score: 0.0284)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#4, score: 0.0284)
- `python-types.md` (python-types.md#16, score: 0.0280)
- `tutorial/path-params-numeric-validations.md` (tutorial/path-params-numeric-validations.md#1, score: 0.0164)

### q38

**Question:** How can you make a query parameter optional without assigning it a specific value?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/query-params.md` (tutorial/query-params.md#4, score: 0.0315)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#12, score: 0.0308)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#10, score: 0.0304)
- `tutorial/query-param-models.md` (tutorial/query-param-models.md#4, score: 0.0304)
- `tutorial/path-params-numeric-validations.md` (tutorial/path-params-numeric-validations.md#1, score: 0.0297)

### q39

**Question:** How can you make a query parameter required in FastAPI?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#4, score: 0.0301)
- `tutorial/body.md` (tutorial/body.md#6, score: 0.0301)
- `tutorial/query-param-models.md` (tutorial/query-param-models.md#4, score: 0.0298)
- `release-notes.md` (release-notes.md#452, score: 0.0291)
- `tutorial/query-param-models.md` (tutorial/query-param-models.md#0, score: 0.0275)

### q48

**Question:** Why does FastAPI consider a query parameter optional when its default value is None?

**Expected source:** `tutorial/query-params-str-validations.md`

**Retrieved sources:**

- `tutorial/query-params.md` (tutorial/query-params.md#2, score: 0.0320)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#12, score: 0.0311)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#10, score: 0.0299)
- `tutorial/query-param-models.md` (tutorial/query-param-models.md#4, score: 0.0294)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#4, score: 0.0294)

### q52

**Question:** How do you declare a query parameter that accepts multiple values in FastAPI?

**Expected source:** `tutorial/query-params-str-validations.md`

**Retrieved sources:**

- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#15, score: 0.0318)
- `tutorial/query-param-models.md` (tutorial/query-param-models.md#0, score: 0.0308)
- `tutorial/body-multiple-params.md` (tutorial/body-multiple-params.md#0, score: 0.0306)
- `tutorial/body-multiple-params.md` (tutorial/body-multiple-params.md#3, score: 0.0298)
- `tutorial/query-param-models.md` (tutorial/query-param-models.md#1, score: 0.0284)

## 7. Unanswerable Questions

- **q21:** How do I connect FastAPI to an Elasticsearch cluster?
- **q22:** Is there an official Terraform module for deploying FastAPI?
- **q23:** How do I reset my company VPN password?
- **q24:** How many vacation days do new hires get?
- **q25:** Which cloud region does our production API run in?

These questions are excluded from Recall@K and MRR. Answer-generation abstention is evaluated separately.

## 8. Conclusion

Hybrid achieved Recall@5 of 74.00% and MRR of 0.5750.
