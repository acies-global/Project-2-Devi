# RAG Retrieval Evaluation Report

**Retrieval method:** Reranked

**Generated:** 2026-12-27T08:16:44+05:30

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

41 / 50 = 0.8200 (82.00%)

### Mean Reciprocal Rank (MRR)

MRR = 0.7050

### Average Retrieval Latency

3.4006 seconds per question.

Latency is measured around the retrieval call. It can include model initialization or other first-call overhead.

## 4. Overall Results

| Metric | Result |
|---|---:|
| Recall@5 | 82.00% |
| MRR | 0.7050 |
| Successful retrievals | 41/50 |
| Failed retrievals | 9 |
| Average latency | 3.4006 seconds |

## 5. Per-Question Results

### q01

**Question:** How do I return an HTTP error such as 404 to the client?

**Expected answer:** Raise an HTTPException.

**Expected source:** `tutorial/handling-errors.md`

**Expected evidence:** To return HTTP responses with errors to the client you use `HTTPException`.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 5.3823 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/handling-errors.md#1` | `tutorial/handling-errors.md` | 6.6633 | Yes |
| 2 | `tutorial/handling-errors.md#2` | `tutorial/handling-errors.md` | 4.8329 | No |
| 3 | `tutorial/response-status-code.md#2` | `tutorial/response-status-code.md` | 4.6240 | No |
| 4 | `tutorial/handling-errors.md#0` | `tutorial/handling-errors.md` | 4.5456 | No |
| 5 | `how-to/authentication-error-status-code.md#0` | `how-to/authentication-error-status-code.md` | 3.4373 | No |

### q02

**Question:** What package must I install before my endpoint can receive uploaded files?

**Expected answer:** python-multipart.

**Expected source:** `tutorial/request-files.md`

**Expected evidence:** To receive uploaded files, first install [`python-multipart`]

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.8522 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/request-files.md#0` | `tutorial/request-files.md` | -0.0048 | Yes |
| 2 | `tutorial/request-forms-and-files.md#0` | `tutorial/request-forms-and-files.md` | -1.5808 | No |
| 3 | `tutorial/index.md#6` | `tutorial/index.md` | -3.4295 | No |
| 4 | `reference/uploadfile.md#0` | `reference/uploadfile.md` | -3.7434 | No |
| 5 | `tutorial/request-files.md#7` | `tutorial/request-files.md` | -4.9224 | No |

### q03

**Question:** How can I serve static files such as images from a directory?

**Expected answer:** Use StaticFiles.

**Expected source:** `tutorial/static-files.md`

**Expected evidence:** You can serve static files automatically from a directory using `StaticFiles`.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.2500 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/static-files.md#0` | `tutorial/static-files.md` | 6.7241 | Yes |
| 2 | `reference/staticfiles.md#0` | `reference/staticfiles.md` | 4.5483 | No |
| 3 | `tutorial/frontend.md#0` | `tutorial/frontend.md` | 3.6988 | No |
| 4 | `how-to/custom-docs-ui-assets.md#8` | `how-to/custom-docs-ui-assets.md` | 1.1892 | No |
| 5 | `tutorial/static-files.md#3` | `tutorial/static-files.md` | 0.8141 | No |

### q04

**Question:** Which decorator do I use to create a middleware?

**Expected answer:** @app.middleware("http") on top of a function.

**Expected source:** `tutorial/middleware.md`

**Expected evidence:** To create a middleware you use the decorator `@app.middleware("http")` on top of a function.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.3765 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/middleware.md#1` | `tutorial/middleware.md` | 7.0520 | Yes |
| 2 | `tutorial/middleware.md#3` | `tutorial/middleware.md` | 4.1566 | No |
| 3 | `advanced/middleware.md#2` | `advanced/middleware.md` | 1.0180 | No |
| 4 | `tutorial/middleware.md#2` | `tutorial/middleware.md` | 0.4458 | No |
| 5 | `advanced/middleware.md#0` | `advanced/middleware.md` | 0.0453 | No |

### q05

**Question:** How do I split path operations across several modules in a bigger application?

**Expected answer:** Use APIRouter in each module.

**Expected source:** `tutorial/bigger-applications.md`

**Expected evidence:** You can create the *path operations* for that module using `APIRouter`.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.1311 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/bigger-applications.md#4` | `tutorial/bigger-applications.md` | 4.0036 | Yes |
| 2 | `tutorial/bigger-applications.md#7` | `tutorial/bigger-applications.md` | 3.9895 | No |
| 3 | `tutorial/bigger-applications.md#8` | `tutorial/bigger-applications.md` | 3.3613 | No |
| 4 | `tutorial/bigger-applications.md#5` | `tutorial/bigger-applications.md` | 2.2983 | No |
| 5 | `tutorial/bigger-applications.md#20` | `tutorial/bigger-applications.md` | 2.1787 | No |

### q06

**Question:** How can I start the server from inside my Python file so I can use a debugger?

**Expected answer:** Call uvicorn.run(app, host="0.0.0.0", port=8000) under if __name__ == "__main__".

**Expected source:** `tutorial/debugging.md`

**Expected evidence:** uvicorn.run(app, host="0.0.0.0", port=8000)

**First relevant rank:** 3

**Reciprocal rank:** 0.3333

**Retrieval latency:** 2.3800 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/debugging.md#3` | `tutorial/debugging.md` | 6.8304 | No |
| 2 | `deployment/manually.md#4` | `deployment/manually.md` | -2.9016 | No |
| 3 | `tutorial/debugging.md#2` | `tutorial/debugging.md` | -2.9032 | Yes |
| 4 | `tutorial/debugging.md#1` | `tutorial/debugging.md` | -5.0602 | No |
| 5 | `deployment/manually.md#1` | `deployment/manually.md` | -5.6070 | No |

### q07

**Question:** How do I require a numeric path parameter to be at least 1?

**Expected answer:** Declare it with ge=1 (greater than or equal).

**Expected source:** `tutorial/path-params-numeric-validations.md`

**Expected evidence:** with `ge=1`, `item_id` will need to be an integer number

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.3454 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/path-params-numeric-validations.md#4` | `tutorial/path-params-numeric-validations.md` | 2.3683 | Yes |
| 2 | `tutorial/path-params-numeric-validations.md#1` | `tutorial/path-params-numeric-validations.md` | 1.7047 | No |
| 3 | `tutorial/path-params-numeric-validations.md#5` | `tutorial/path-params-numeric-validations.md` | 1.6953 | No |
| 4 | `tutorial/path-params-numeric-validations.md#2` | `tutorial/path-params-numeric-validations.md` | 1.5630 | No |
| 5 | `tutorial/path-params-numeric-validations.md#3` | `tutorial/path-params-numeric-validations.md` | 0.3028 | No |

### q08

**Question:** Which library does the SQL databases tutorial use, and what is it built on?

**Expected answer:** SQLModel, built on SQLAlchemy and Pydantic.

**Expected source:** `tutorial/sql-databases.md`

**Expected evidence:** **SQLModel** is built on top of [SQLAlchemy](https://www.sqlalchemy.org/) and Pydantic.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.7184 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/sql-databases.md#0` | `tutorial/sql-databases.md` | 3.6555 | Yes |
| 2 | `tutorial/sql-databases.md#21` | `tutorial/sql-databases.md` | 1.2841 | No |
| 3 | `tutorial/sql-databases.md#1` | `tutorial/sql-databases.md` | 1.1112 | No |
| 4 | `how-to/testing-database.md#0` | `how-to/testing-database.md` | 0.0401 | No |
| 5 | `tutorial/sql-databases.md#4` | `tutorial/sql-databases.md` | -1.2883 | No |

### q09

**Question:** Which class handles OAuth2 password flow with a bearer token?

**Expected answer:** OAuth2PasswordBearer.

**Expected source:** `tutorial/security/first-steps.md`

**Expected evidence:** We do that using the `OAuth2PasswordBearer` class.

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 2.2190 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/oauth2-jwt.md#8` | `tutorial/security/oauth2-jwt.md` | 6.0577 | No |
| 2 | `tutorial/security/first-steps.md#6` | `tutorial/security/first-steps.md` | 5.9138 | Yes |
| 3 | `tutorial/security/oauth2-jwt.md#0` | `tutorial/security/oauth2-jwt.md` | 4.8015 | No |
| 4 | `tutorial/security/simple-oauth2.md#3` | `tutorial/security/simple-oauth2.md` | 4.7350 | No |
| 5 | `tutorial/security/simple-oauth2.md#10` | `tutorial/security/simple-oauth2.md` | 4.3428 | No |

### q10

**Question:** Where can I see the raw OpenAPI schema my app generates?

**Expected answer:** At /openapi.json, for example http://127.0.0.1:8000/openapi.json.

**Expected source:** `tutorial/first-steps.md`

**Expected evidence:** You can see it directly at: [http://127.0.0.1:8000/openapi.json]

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 4.4712 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/first-steps.md#7` | `tutorial/first-steps.md` | 6.7205 | Yes |
| 2 | `advanced/generate-clients.md#2` | `advanced/generate-clients.md` | 2.8590 | No |
| 3 | `how-to/extending-openapi.md#1` | `how-to/extending-openapi.md` | 2.7961 | No |
| 4 | `how-to/extending-openapi.md#0` | `how-to/extending-openapi.md` | 2.7956 | No |
| 5 | `tutorial/body.md#3` | `tutorial/body.md` | 2.0244 | No |

### q11

**Question:** What is the URL of the alternative documentation page?

**Expected answer:** /redoc, served by ReDoc.

**Expected source:** `tutorial/first-steps.md`

**Expected evidence:** And now, go to [http://127.0.0.1:8000/redoc]

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.4581 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/first-steps.md#4` | `tutorial/first-steps.md` | 2.3992 | Yes |
| 2 | `tutorial/path-params.md#5` | `tutorial/path-params.md` | 0.8537 | No |
| 3 | `index.md#12` | `index.md` | -2.6498 | No |
| 4 | `tutorial/metadata.md#8` | `tutorial/metadata.md` | -2.9367 | No |
| 5 | `features.md#1` | `features.md` | -3.7878 | No |

### q12

**Question:** How do I convert a Pydantic model into JSON-compatible data, for example to store it in a database?

**Expected answer:** Use the jsonable_encoder() function.

**Expected source:** `tutorial/encoder.md`

**Expected evidence:** provides a `jsonable_encoder()` function

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.4075 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/encoder.md#0` | `tutorial/encoder.md` | 7.1438 | Yes |
| 2 | `advanced/response-directly.md#2` | `advanced/response-directly.md` | 6.0956 | No |
| 3 | `tutorial/encoder.md#1` | `tutorial/encoder.md` | 5.7038 | No |
| 4 | `tutorial/schema-extra-example.md#1` | `tutorial/schema-extra-example.md` | 5.5214 | No |
| 5 | `tutorial/first-steps.md#18` | `tutorial/first-steps.md` | 5.2296 | No |

### q13

**Question:** Do I set the response status_code on the decorator or on the function?

**Expected answer:** On the decorator, for example @app.post(..., status_code=201).

**Expected source:** `tutorial/response-status-code.md`

**Expected evidence:** Notice that `status_code` is a parameter of the "decorator" method

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 2.3222 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/path-operation-configuration.md#0` | `tutorial/path-operation-configuration.md` | 6.1948 | No |
| 2 | `tutorial/response-status-code.md#0` | `tutorial/response-status-code.md` | 5.9611 | Yes |
| 3 | `advanced/response-change-status-code.md#1` | `advanced/response-change-status-code.md` | 4.1614 | No |
| 4 | `tutorial/response-model.md#17` | `tutorial/response-model.md` | 3.0899 | No |
| 5 | `tutorial/response-model.md#21` | `tutorial/response-model.md` | 2.4226 | No |

### q14

**Question:** What do I need to install to use TestClient?

**Expected answer:** httpx.

**Expected source:** `tutorial/testing.md`

**Expected evidence:** To use `TestClient`, first install [`httpx`]

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.6560 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/testing.md#1` | `tutorial/testing.md` | 4.7169 | Yes |
| 2 | `reference/testclient.md#0` | `reference/testclient.md` | 2.9381 | No |
| 3 | `advanced/testing-events.md#0` | `advanced/testing-events.md` | 1.4600 | No |
| 4 | `advanced/testing-websockets.md#0` | `advanced/testing-websockets.md` | 1.1795 | No |
| 5 | `release-notes.md#418` | `release-notes.md` | -0.0628 | No |

### q15

**Question:** How do I run some work after the response has been sent, such as sending an email?

**Expected answer:** Add a BackgroundTasks parameter to the path operation function and add tasks to it.

**Expected source:** `tutorial/background-tasks.md`

**Expected evidence:** First, import `BackgroundTasks` and define a parameter in your *path operation function*

**Retrieval result:** Failed

**Retrieval latency:** 2.2013 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/background-tasks.md#0` | `tutorial/background-tasks.md` | 6.5100 | No |
| 2 | `tutorial/middleware.md#2` | `tutorial/middleware.md` | 1.5045 | No |
| 3 | `reference/background.md#0` | `reference/background.md` | 1.3310 | No |
| 4 | `tutorial/background-tasks.md#3` | `tutorial/background-tasks.md` | 1.0700 | No |
| 5 | `advanced/advanced-dependencies.md#7` | `advanced/advanced-dependencies.md` | 0.2976 | No |

### q16

**Question:** Can I set allow_origins to ['*'] when allow_credentials is True?

**Expected answer:** No; with credentials allowed, origins, methods and headers must be listed explicitly.

**Expected source:** `tutorial/cors.md`

**Expected evidence:** None of `allow_origins`, `allow_methods` and `allow_headers` can be set to `['*']` if `allow_credentials` is set to `True`.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.6812 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/cors.md#5` | `tutorial/cors.md` | 8.0522 | Yes |
| 2 | `tutorial/cors.md#4` | `tutorial/cors.md` | 5.8134 | Yes |
| 3 | `tutorial/cors.md#2` | `tutorial/cors.md` | 3.0238 | No |
| 4 | `tutorial/cors.md#3` | `tutorial/cors.md` | 0.6108 | No |
| 5 | `release-notes.md#524` | `release-notes.md` | -5.3109 | No |

### q17

**Question:** How do I limit a query parameter to at most 50 characters?

**Expected answer:** Use Query(max_length=50) inside Annotated.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** set the parameter `max_length` to `50`

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.4155 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 5.0729 | Yes |
| 2 | `tutorial/query-params-str-validations.md#1` | `tutorial/query-params-str-validations.md` | 2.7509 | No |
| 3 | `tutorial/query-params.md#0` | `tutorial/query-params.md` | 2.5378 | No |
| 4 | `tutorial/query-params.md#1` | `tutorial/query-params.md` | 2.0565 | No |
| 5 | `tutorial/query-params-str-validations.md#5` | `tutorial/query-params-str-validations.md` | 0.7858 | No |

### q18

**Question:** What command runs my app in development mode if I give it a file path?

**Expected answer:** fastapi dev main.py (the CLI guesses the app object).

**Expected source:** `tutorial/first-steps.md`

**Expected evidence:** pass the file path to the `fastapi dev` command

**Retrieval result:** Failed

**Retrieval latency:** 2.6640 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/first-steps.md#21` | `tutorial/first-steps.md` | 4.2647 | No |
| 2 | `index.md#10` | `index.md` | 1.9738 | No |
| 3 | `fastapi-cli.md#5` | `fastapi-cli.md` | 1.7383 | No |
| 4 | `fastapi-cli.md#0` | `fastapi-cli.md` | 0.1083 | No |
| 5 | `tutorial/frontend.md#0` | `tutorial/frontend.md` | 0.0683 | No |

### q19

**Question:** How do I declare a dependency in a path operation function?

**Expected answer:** Use Depends with a new parameter.

**Expected source:** `tutorial/dependencies/index.md`

**Expected evidence:** use `Depends` with a new parameter

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.7784 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/dependencies/index.md#3` | `tutorial/dependencies/index.md` | 8.0820 | Yes |
| 2 | `tutorial/dependencies/index.md#4` | `tutorial/dependencies/index.md` | 7.9289 | No |
| 3 | `tutorial/dependencies/dependencies-in-path-operation-decorators.md#0` | `tutorial/dependencies/dependencies-in-path-operation-decorators.md` | 7.3196 | No |
| 4 | `advanced/security/oauth2-scopes.md#6` | `advanced/security/oauth2-scopes.md` | 7.0522 | No |
| 5 | `tutorial/dependencies/index.md#6` | `tutorial/dependencies/index.md` | 6.8184 | No |

### q20

**Question:** Where are the interactive API docs when running locally?

**Expected answer:** http://127.0.0.1:8000/docs

**Expected source:** `tutorial/first-steps.md`

**Expected evidence:** Now go to [http://127.0.0.1:8000/docs]

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 5.4803 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `index.md#12` | `index.md` | 1.2493 | No |
| 2 | `tutorial/first-steps.md#3` | `tutorial/first-steps.md` | 0.7192 | Yes |
| 3 | `advanced/behind-a-proxy.md#13` | `advanced/behind-a-proxy.md` | 0.6364 | No |
| 4 | `advanced/behind-a-proxy.md#10` | `advanced/behind-a-proxy.md` | -0.0160 | No |
| 5 | `advanced/strict-content-type.md#1` | `advanced/strict-content-type.md` | -0.0255 | No |

### q26

**Question:** What should the token endpoint return?

**Expected answer:** A JSON object.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** The response of the `token` endpoint must be a JSON object.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.6501 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/simple-oauth2.md#10` | `tutorial/security/simple-oauth2.md` | 5.5059 | Yes |
| 2 | `tutorial/security/first-steps.md#5` | `tutorial/security/first-steps.md` | -0.8595 | No |
| 3 | `tutorial/security/oauth2-jwt.md#7` | `tutorial/security/oauth2-jwt.md` | -0.9204 | No |
| 4 | `advanced/security/oauth2-scopes.md#5` | `advanced/security/oauth2-scopes.md` | -1.4873 | No |
| 5 | `tutorial/security/first-steps.md#10` | `tutorial/security/first-steps.md` | -1.9748 | No |

### q27

**Question:** What should the token_type be when using Bearer tokens?

**Expected answer:** The token type should be bearer.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** In our case, as we are using "Bearer" tokens, the token type should be "`bearer`".

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.7350 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/simple-oauth2.md#10` | `tutorial/security/simple-oauth2.md` | 8.0173 | Yes |
| 2 | `tutorial/security/oauth2-jwt.md#11` | `tutorial/security/oauth2-jwt.md` | 2.1420 | No |
| 3 | `tutorial/security/first-steps.md#6` | `tutorial/security/first-steps.md` | 1.6378 | No |
| 4 | `tutorial/security/oauth2-jwt.md#1` | `tutorial/security/oauth2-jwt.md` | 0.9709 | No |
| 5 | `tutorial/security/oauth2-jwt.md#10` | `tutorial/security/oauth2-jwt.md` | 0.6975 | No |

### q28

**Question:** Which field should contain the access token in the token response?

**Expected answer:** The access_token field should contain a string with the access token.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** And it should have an `access_token`, with a string containing our access token.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.9737 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/simple-oauth2.md#10` | `tutorial/security/simple-oauth2.md` | 5.0882 | Yes |
| 2 | `tutorial/security/oauth2-jwt.md#12` | `tutorial/security/oauth2-jwt.md` | -2.5334 | No |
| 3 | `tutorial/security/oauth2-jwt.md#8` | `tutorial/security/oauth2-jwt.md` | -2.8529 | No |
| 4 | `tutorial/security/first-steps.md#10` | `tutorial/security/first-steps.md` | -3.8896 | No |
| 5 | `tutorial/security/oauth2-jwt.md#9` | `tutorial/security/oauth2-jwt.md` | -4.0211 | No |

### q29

**Question:** Why should an application avoid storing plaintext passwords?

**Expected answer:** It should use password hashing instead of storing plaintext passwords.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** You should never save plaintext passwords, so, we'll use the (fake) password hashing system.

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 2.6838 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/extra-models.md#0` | `tutorial/extra-models.md` | 2.7045 | No |
| 2 | `tutorial/security/simple-oauth2.md#6` | `tutorial/security/simple-oauth2.md` | 0.0240 | Yes |
| 3 | `tutorial/security/oauth2-jwt.md#4` | `tutorial/security/oauth2-jwt.md` | -1.4786 | No |
| 4 | `tutorial/security/simple-oauth2.md#8` | `tutorial/security/simple-oauth2.md` | -1.9432 | No |
| 5 | `tutorial/response-model.md#5` | `tutorial/response-model.md` | -3.0465 | No |

### q30

**Question:** What does an attacker obtain if a database containing hashed passwords is stolen?

**Expected answer:** The attacker gets password hashes instead of plaintext passwords.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** If your database is stolen, the thief won't have your users' plaintext passwords, only the hashes.

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 2.6749 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/oauth2-jwt.md#4` | `tutorial/security/oauth2-jwt.md` | 4.3366 | No |
| 2 | `tutorial/security/simple-oauth2.md#8` | `tutorial/security/simple-oauth2.md` | 4.0734 | Yes |
| 3 | `tutorial/security/oauth2-jwt.md#7` | `tutorial/security/oauth2-jwt.md` | -2.1238 | No |
| 4 | `release-notes.md#579` | `release-notes.md` | -4.3149 | No |
| 5 | `tutorial/extra-models.md#0` | `tutorial/extra-models.md` | -4.3993 | No |

### q31

**Question:** What does FastAPI do with the output data when a response_model is declared?

**Expected answer:** FastAPI converts and filters the output data to match the response_model type declaration.

**Expected source:** `tutorial/response-model.md`

**Expected evidence:** FastAPI will use this `response_model` to do all the data documentation, validation, etc. and also to convert and filter the output data to its type declaration.

**Retrieval result:** Failed

**Retrieval latency:** 2.8008 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/response-model.md#6` | `tutorial/response-model.md` | 6.7757 | No |
| 2 | `advanced/response-directly.md#4` | `advanced/response-directly.md` | 5.9992 | No |
| 3 | `advanced/custom-response.md#1` | `advanced/custom-response.md` | 5.9330 | No |
| 4 | `tutorial/response-model.md#4` | `tutorial/response-model.md` | 5.3286 | No |
| 5 | `tutorial/response-model.md#11` | `tutorial/response-model.md` | 5.2718 | No |

### q32

**Question:** How does FastAPI identify a function parameter as a query parameter?

**Expected answer:** Function parameters that are not part of the path parameters are automatically interpreted as query parameters.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** When you declare other function parameters that are not part of the path parameters, they are automatically interpreted as "query" parameters.

**Retrieval result:** Failed

**Retrieval latency:** 2.8025 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/body.md#6` | `tutorial/body.md` | 7.3307 | No |
| 2 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 6.7998 | No |
| 3 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 5.8757 | No |
| 4 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 5.8429 | No |
| 5 | `tutorial/query-param-models.md#1` | `tutorial/query-param-models.md` | 5.6811 | No |

### q33

**Question:** What happens when a query parameter has a default value in FastAPI?

**Expected answer:** The query parameter becomes optional, and FastAPI uses the default value when the parameter is not provided in the URL.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** As query parameters are not a fixed part of a path, they can be optional and can have default values.

**Retrieval result:** Failed

**Retrieval latency:** 2.5178 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 5.8629 | No |
| 2 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 5.5234 | No |
| 3 | `tutorial/query-params-str-validations.md#5` | `tutorial/query-params-str-validations.md` | 5.2417 | No |
| 4 | `tutorial/query-params-str-validations.md#7` | `tutorial/query-params-str-validations.md` | 5.2272 | No |
| 5 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 5.1723 | No |

### q34

**Question:** What does FastAPI do when a request arrives and a dependency is declared using Depends?

**Expected answer:** FastAPI calls the dependency function with the correct parameters, gets its result, and assigns that result to the corresponding parameter in the path operation function.

**Expected source:** `tutorial/dependencies/index.md`

**Expected evidence:** Whenever a new request arrives, FastAPI will take care of: Calling your dependency ("dependable") function with the correct parameters. Get the result from your function. Assign that result to the parameter in your path operation function.

**Retrieval result:** Failed

**Retrieval latency:** 3.1610 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `release-notes.md#583` | `release-notes.md` | 4.9253 | No |
| 2 | `tutorial/dependencies/index.md#4` | `tutorial/dependencies/index.md` | 4.4023 | No |
| 3 | `tutorial/dependencies/index.md#7` | `tutorial/dependencies/index.md` | 4.3851 | No |
| 4 | `tutorial/dependencies/dependencies-with-yield.md#9` | `tutorial/dependencies/dependencies-with-yield.md` | 4.1915 | No |
| 5 | `tutorial/dependencies/classes-as-dependencies.md#4` | `tutorial/dependencies/classes-as-dependencies.md` | 4.0792 | No |

### q35

**Question:** Why can a path parameter declared with Path not have a default value?

**Expected answer:** A path parameter is always required because it must be part of the URL path.

**Expected source:** `tutorial/path-params-numeric-validations.md`

**Expected evidence:** A path parameter is always required because it has to be part of the URL path. Adding `None` to its type does not make it optional. A parameter declared with `Path` cannot have a default value.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 3.0033 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/path-params-numeric-validations.md#1` | `tutorial/path-params-numeric-validations.md` | 7.3815 | Yes |
| 2 | `tutorial/path-params-numeric-validations.md#2` | `tutorial/path-params-numeric-validations.md` | 6.1855 | No |
| 3 | `tutorial/query-params.md#4` | `tutorial/query-params.md` | 5.5068 | No |
| 4 | `tutorial/path-params-numeric-validations.md#3` | `tutorial/path-params-numeric-validations.md` | 5.2981 | No |
| 5 | `tutorial/body.md#6` | `tutorial/body.md` | 4.8424 | No |

### q36

**Question:** What happens when an invalid boolean value is provided for a boolean query parameter?

**Expected answer:** FastAPI returns a 422 validation error when the value is empty or unrecognized.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** An empty value (`?short=`) or an unrecognized value (for example, `?short=maybe`) produces a `422` validation error.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.8924 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params.md#3` | `tutorial/query-params.md` | 0.0301 | Yes |
| 2 | `tutorial/query-params-str-validations.md#5` | `tutorial/query-params-str-validations.md` | -0.8319 | No |
| 3 | `release-notes.md#34` | `release-notes.md` | -1.1467 | No |
| 4 | `tutorial/query-params-str-validations.md#12` | `tutorial/query-params-str-validations.md` | -1.3915 | No |
| 5 | `release-notes.md#7` | `release-notes.md` | -1.6049 | No |

### q37

**Question:** How does FastAPI convert a query parameter declared with a Python type annotation?

**Expected answer:** FastAPI converts the incoming string value to the declared Python type and validates it.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** But when you declare them with Python types (in the example above, as `int`), they are converted to that type and validated against it.

**Retrieval result:** Failed

**Retrieval latency:** 2.9607 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/body.md#2` | `tutorial/body.md` | 6.9357 | No |
| 2 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 5.7838 | No |
| 3 | `python-types.md#16` | `python-types.md` | 5.6575 | No |
| 4 | `tutorial/query-params-str-validations.md#2` | `tutorial/query-params-str-validations.md` | 5.6181 | No |
| 5 | `tutorial/body.md#6` | `tutorial/body.md` | 5.4149 | No |

### q38

**Question:** How can you make a query parameter optional without assigning it a specific value?

**Expected answer:** Set its default value to None.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** The same way, you can declare optional query parameters, by setting their default to `None`:

**First relevant rank:** 3

**Reciprocal rank:** 0.3333

**Retrieval latency:** 6.4667 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params.md#4` | `tutorial/query-params.md` | 8.5524 | No |
| 2 | `tutorial/query-params-str-validations.md#12` | `tutorial/query-params-str-validations.md` | 6.3341 | No |
| 3 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 5.6961 | Yes |
| 4 | `tutorial/query-params-str-validations.md#10` | `tutorial/query-params-str-validations.md` | 5.6909 | No |
| 5 | `tutorial/query-params-str-validations.md#11` | `tutorial/query-params-str-validations.md` | 5.6605 | No |

### q39

**Question:** How can you make a query parameter required in FastAPI?

**Expected answer:** Do not declare a default value for the query parameter.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** But when you want to make a query parameter required, you can just not declare any default value:

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 4.8821 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 7.2577 | No |
| 2 | `tutorial/query-params.md#4` | `tutorial/query-params.md` | 7.0727 | Yes |
| 3 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 6.7481 | No |
| 4 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 6.6629 | No |
| 5 | `tutorial/query-params-str-validations.md#11` | `tutorial/query-params-str-validations.md` | 6.6596 | No |

### q40

**Question:** What happens when a path parameter declared as an integer receives a non-integer string?

**Expected answer:** FastAPI returns a validation error because the supplied value cannot be parsed as an integer.

**Expected source:** `tutorial/path-params.md`

**Expected evidence:** because the path parameter `item_id` had a value of `"foo"`, which is not an `int`.

**First relevant rank:** 4

**Reciprocal rank:** 0.2500

**Retrieval latency:** 4.6831 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/path-params.md#0` | `tutorial/path-params.md` | 0.5641 | No |
| 2 | `tutorial/path-params.md#4` | `tutorial/path-params.md` | 0.5097 | No |
| 3 | `tutorial/query-params.md#4` | `tutorial/query-params.md` | 0.0592 | No |
| 4 | `tutorial/path-params.md#3` | `tutorial/path-params.md` | -0.4811 | Yes |
| 5 | `tutorial/path-params-numeric-validations.md#1` | `tutorial/path-params-numeric-validations.md` | -0.5351 | No |

### q41

**Question:** How can you prevent clients from sending extra query parameters in FastAPI?

**Expected answer:** Use Pydantic model configuration with extra set to forbid.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** You can use Pydantic's model configuration to `forbid` any `extra` fields:

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 5.0050 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#2` | `tutorial/query-param-models.md` | 4.7500 | Yes |
| 2 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 4.6349 | No |
| 3 | `tutorial/header-param-models.md#5` | `tutorial/header-param-models.md` | 4.6348 | No |
| 4 | `release-notes.md#259` | `release-notes.md` | 3.6760 | No |
| 5 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 2.9322 | No |

### q42

**Question:** What happens when a client sends an extra query parameter that is forbidden?

**Expected answer:** FastAPI returns an error response indicating that the extra query parameter is not allowed.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** If a client tries to send some **extra** data in the **query parameters**, they will receive an **error** response.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 3.8648 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#2` | `tutorial/query-param-models.md` | 5.0111 | Yes |
| 2 | `tutorial/header-param-models.md#2` | `tutorial/header-param-models.md` | 2.7311 | No |
| 3 | `tutorial/header-param-models.md#5` | `tutorial/header-param-models.md` | 2.3192 | No |
| 4 | `tutorial/header-param-models.md#4` | `tutorial/header-param-models.md` | 0.2280 | No |
| 5 | `tutorial/query-params-str-validations.md#12` | `tutorial/query-params-str-validations.md` | -0.0306 | No |

### q43

**Question:** Can multiple query parameter models be declared in a FastAPI endpoint?

**Expected answer:** Yes, multiple query parameter models can be declared and combined with individual query parameters or dependencies.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** You can declare multiple query parameter models, and combine them with individual query parameters or dependencies.

**First relevant rank:** 3

**Reciprocal rank:** 0.3333

**Retrieval latency:** 4.6684 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 6.6411 | No |
| 2 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 5.8893 | No |
| 3 | `tutorial/query-param-models.md#3` | `tutorial/query-param-models.md` | 5.4982 | Yes |
| 4 | `tutorial/cookie-param-models.md#0` | `tutorial/cookie-param-models.md` | 5.4445 | No |
| 5 | `tutorial/body-multiple-params.md#3` | `tutorial/body-multiple-params.md` | 5.1188 | No |

### q44

**Question:** How are query parameters handled when multiple parameter models are combined?

**Expected answer:** The request parameters remain at the same level, and each model validates its parameters independently.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** The request parameters stay at the same level.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 3.7577 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#3` | `tutorial/query-param-models.md` | 7.6954 | Yes |
| 2 | `tutorial/header-param-models.md#4` | `tutorial/header-param-models.md` | 6.1857 | No |
| 3 | `tutorial/cookie-param-models.md#5` | `tutorial/cookie-param-models.md` | 5.8719 | No |
| 4 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 5.0285 | No |
| 5 | `tutorial/query-params-str-validations.md#13` | `tutorial/query-params-str-validations.md` | 3.9583 | No |

### q45

**Question:** What happens when two query parameter models share the same parameter name or alias?

**Expected answer:** Each model validates that request parameter independently.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** If models share a parameter name or alias, each model validates that request parameter independently.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 3.5233 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#3` | `tutorial/query-param-models.md` | 6.3152 | Yes |
| 2 | `tutorial/header-param-models.md#4` | `tutorial/header-param-models.md` | 2.4990 | No |
| 3 | `tutorial/query-params-str-validations.md#17` | `tutorial/query-params-str-validations.md` | 1.5316 | No |
| 4 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 0.9374 | No |
| 5 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 0.7743 | No |

### q46

**Question:** How can you make a query parameter model optional in FastAPI?

**Expected answer:** Declare the model with | None and provide a default value of None.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** Declare a query parameter model with `| None` and a default of `None` to make the group optional.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 5.0945 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 9.0905 | Yes |
| 2 | `tutorial/header-param-models.md#5` | `tutorial/header-param-models.md` | 7.8189 | No |
| 3 | `tutorial/cookie-param-models.md#6` | `tutorial/cookie-param-models.md` | 7.8137 | No |
| 4 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 7.7954 | No |
| 5 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 7.0145 | No |

### q47

**Question:** What happens if only one field of an optional date range query parameter model is provided?

**Expected answer:** FastAPI validates the model and requires both fields if either field is provided.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** If either is sent, FastAPI validates the model and requires both fields.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 6.3461 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 5.1447 | Yes |
| 2 | `tutorial/header-param-models.md#5` | `tutorial/header-param-models.md` | 2.0694 | No |
| 3 | `tutorial/cookie-param-models.md#6` | `tutorial/cookie-param-models.md` | 1.2379 | No |
| 4 | `tutorial/request-form-models.md#4` | `tutorial/request-form-models.md` | -1.2684 | No |
| 5 | `tutorial/query-param-models.md#3` | `tutorial/query-param-models.md` | -1.3194 | No |

### q48

**Question:** Why does FastAPI consider a query parameter optional when its default value is None?

**Expected answer:** The default value None tells FastAPI that the parameter is not required.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** FastAPI will know that the value of `q` is not required because of the default value `= None`.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 6.0518 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 6.8749 | Yes |
| 2 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 6.7763 | No |
| 3 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 6.1976 | No |
| 4 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 6.0585 | No |
| 5 | `tutorial/header-param-models.md#5` | `tutorial/header-param-models.md` | 5.5581 | No |

### q49

**Question:** Which Python imports are needed to add additional query parameter validation using Annotated?

**Expected answer:** Import Query from fastapi and Annotated from typing.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** * `Query` from `fastapi`
* `Annotated` from `typing`

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 4.5067 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#1` | `tutorial/query-params-str-validations.md` | 5.2925 | Yes |
| 2 | `tutorial/query-params-str-validations.md#2` | `tutorial/query-params-str-validations.md` | 4.4034 | No |
| 3 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 4.3253 | No |
| 4 | `tutorial/body-multiple-params.md#4` | `tutorial/body-multiple-params.md` | 3.7487 | No |
| 5 | `tutorial/path-params-numeric-validations.md#0` | `tutorial/path-params-numeric-validations.md` | 3.7260 | No |

### q50

**Question:** How can you restrict an optional query parameter to a maximum length of 50 characters?

**Expected answer:** Use Annotated with Query(max_length=50) and give the parameter a default value of None.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** add `Query` inside of `Annotated`, and set the parameter `max_length` to `50`:

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 3.2625 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 5.3292 | Yes |
| 2 | `tutorial/query-params-str-validations.md#1` | `tutorial/query-params-str-validations.md` | 3.6610 | No |
| 3 | `tutorial/query-params-str-validations.md#5` | `tutorial/query-params-str-validations.md` | 2.3721 | No |
| 4 | `tutorial/query-params-str-validations.md#10` | `tutorial/query-params-str-validations.md` | -0.2088 | No |
| 5 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | -0.2351 | No |

### q51

**Question:** What are the benefits of using Annotated for FastAPI query parameter validation?

**Expected answer:** It provides validation, clear error messages, and documents the parameter in the OpenAPI schema.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** * **Validate** the data making sure that the max length is 50 characters
* Show a **clear error** for the client when the data is not valid
* **Document** the parameter in the OpenAPI schema

**Retrieval result:** Failed

**Retrieval latency:** 3.9698 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#7` | `tutorial/query-params-str-validations.md` | 5.3186 | No |
| 2 | `tutorial/query-params-str-validations.md#2` | `tutorial/query-params-str-validations.md` | 4.4117 | No |
| 3 | `release-notes.md#398` | `release-notes.md` | 3.8128 | No |
| 4 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 3.4776 | No |
| 5 | `tutorial/query-params-str-validations.md#8` | `tutorial/query-params-str-validations.md` | 3.4418 | No |

### q52

**Question:** How do you declare a query parameter that accepts multiple values in FastAPI?

**Expected answer:** Use Query explicitly and declare the parameter with a list type, such as list[str].

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** When you define a query parameter explicitly with `Query` you can also declare it to receive a list of values

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.9805 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#13` | `tutorial/query-params-str-validations.md` | 7.2251 | Yes |
| 2 | `tutorial/query-params.md#3` | `tutorial/query-params.md` | 6.5444 | No |
| 3 | `tutorial/body-multiple-params.md#3` | `tutorial/body-multiple-params.md` | 6.5386 | No |
| 4 | `tutorial/body-multiple-params.md#0` | `tutorial/body-multiple-params.md` | 6.4563 | No |
| 5 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 6.0382 | No |

### q53

**Question:** What is the difference between using list and list[int] as a query parameter type?

**Expected answer:** list[int] validates that the list contains integers, whereas list alone does not validate the contents.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** But `list` alone wouldn't.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 3.8210 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#15` | `tutorial/query-params-str-validations.md` | 4.6012 | Yes |
| 2 | `tutorial/body-nested-models.md#1` | `tutorial/body-nested-models.md` | 1.9950 | No |
| 3 | `tutorial/query-params.md#0` | `tutorial/query-params.md` | 1.7414 | No |
| 4 | `tutorial/query-params-str-validations.md#13` | `tutorial/query-params-str-validations.md` | 1.2649 | No |
| 5 | `python-types.md#8` | `python-types.md` | 1.2279 | No |

### q54

**Question:** How can you mark a query parameter as deprecated in FastAPI?

**Expected answer:** Pass deprecated=True to Query.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** Then pass the parameter `deprecated=True` to `Query`:

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.9590 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#18` | `tutorial/query-params-str-validations.md` | 5.7773 | Yes |
| 2 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 4.1489 | No |
| 3 | `tutorial/path-operation-configuration.md#4` | `tutorial/path-operation-configuration.md` | 3.8093 | No |
| 4 | `release-notes.md#26` | `release-notes.md` | 3.5809 | No |
| 5 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 3.5806 | No |

### q55

**Question:** Can FastAPI query parameters contain an explicit null value like JSON request bodies?

**Expected answer:** No. Query parameters are received as strings, so values such as None or null are sent as strings. JSON request bodies can contain an explicit null value.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** JSON request bodies, unlike query parameters, can contain an explicit `null` value.

**Retrieval result:** Failed

**Retrieval latency:** 3.1406 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `release-notes.md#30` | `release-notes.md` | 7.8034 | No |
| 2 | `tutorial/body-multiple-params.md#3` | `tutorial/body-multiple-params.md` | 3.3475 | No |
| 3 | `tutorial/body.md#6` | `tutorial/body.md` | 3.2684 | No |
| 4 | `tutorial/schema-extra-example.md#7` | `tutorial/schema-extra-example.md` | 3.1930 | No |
| 5 | `release-notes.md#494` | `release-notes.md` | 2.6434 | No |

## 6. Retrieval Failure Analysis

9 answerable questions did not retrieve a relevant chunk in the top 5.

### q15

**Question:** How do I run some work after the response has been sent, such as sending an email?

**Expected source:** `tutorial/background-tasks.md`

**Retrieved sources:**

- `tutorial/background-tasks.md` (tutorial/background-tasks.md#0, score: 6.5100)
- `tutorial/middleware.md` (tutorial/middleware.md#2, score: 1.5045)
- `reference/background.md` (reference/background.md#0, score: 1.3310)
- `tutorial/background-tasks.md` (tutorial/background-tasks.md#3, score: 1.0700)
- `advanced/advanced-dependencies.md` (advanced/advanced-dependencies.md#7, score: 0.2976)

### q18

**Question:** What command runs my app in development mode if I give it a file path?

**Expected source:** `tutorial/first-steps.md`

**Retrieved sources:**

- `tutorial/first-steps.md` (tutorial/first-steps.md#21, score: 4.2647)
- `index.md` (index.md#10, score: 1.9738)
- `fastapi-cli.md` (fastapi-cli.md#5, score: 1.7383)
- `fastapi-cli.md` (fastapi-cli.md#0, score: 0.1083)
- `tutorial/frontend.md` (tutorial/frontend.md#0, score: 0.0683)

### q31

**Question:** What does FastAPI do with the output data when a response_model is declared?

**Expected source:** `tutorial/response-model.md`

**Retrieved sources:**

- `tutorial/response-model.md` (tutorial/response-model.md#6, score: 6.7757)
- `advanced/response-directly.md` (advanced/response-directly.md#4, score: 5.9992)
- `advanced/custom-response.md` (advanced/custom-response.md#1, score: 5.9330)
- `tutorial/response-model.md` (tutorial/response-model.md#4, score: 5.3286)
- `tutorial/response-model.md` (tutorial/response-model.md#11, score: 5.2718)

### q32

**Question:** How does FastAPI identify a function parameter as a query parameter?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/body.md` (tutorial/body.md#6, score: 7.3307)
- `tutorial/query-params.md` (tutorial/query-params.md#2, score: 6.7998)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#4, score: 5.8757)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#0, score: 5.8429)
- `tutorial/query-param-models.md` (tutorial/query-param-models.md#1, score: 5.6811)

### q33

**Question:** What happens when a query parameter has a default value in FastAPI?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#0, score: 5.8629)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#4, score: 5.5234)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#5, score: 5.2417)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#7, score: 5.2272)
- `tutorial/query-params.md` (tutorial/query-params.md#2, score: 5.1723)

### q34

**Question:** What does FastAPI do when a request arrives and a dependency is declared using Depends?

**Expected source:** `tutorial/dependencies/index.md`

**Retrieved sources:**

- `release-notes.md` (release-notes.md#583, score: 4.9253)
- `tutorial/dependencies/index.md` (tutorial/dependencies/index.md#4, score: 4.4023)
- `tutorial/dependencies/index.md` (tutorial/dependencies/index.md#7, score: 4.3851)
- `tutorial/dependencies/dependencies-with-yield.md` (tutorial/dependencies/dependencies-with-yield.md#9, score: 4.1915)
- `tutorial/dependencies/classes-as-dependencies.md` (tutorial/dependencies/classes-as-dependencies.md#4, score: 4.0792)

### q37

**Question:** How does FastAPI convert a query parameter declared with a Python type annotation?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/body.md` (tutorial/body.md#2, score: 6.9357)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#4, score: 5.7838)
- `python-types.md` (python-types.md#16, score: 5.6575)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#2, score: 5.6181)
- `tutorial/body.md` (tutorial/body.md#6, score: 5.4149)

### q51

**Question:** What are the benefits of using Annotated for FastAPI query parameter validation?

**Expected source:** `tutorial/query-params-str-validations.md`

**Retrieved sources:**

- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#7, score: 5.3186)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#2, score: 4.4117)
- `release-notes.md` (release-notes.md#398, score: 3.8128)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#4, score: 3.4776)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#8, score: 3.4418)

### q55

**Question:** Can FastAPI query parameters contain an explicit null value like JSON request bodies?

**Expected source:** `tutorial/query-params-str-validations.md`

**Retrieved sources:**

- `release-notes.md` (release-notes.md#30, score: 7.8034)
- `tutorial/body-multiple-params.md` (tutorial/body-multiple-params.md#3, score: 3.3475)
- `tutorial/body.md` (tutorial/body.md#6, score: 3.2684)
- `tutorial/schema-extra-example.md` (tutorial/schema-extra-example.md#7, score: 3.1930)
- `release-notes.md` (release-notes.md#494, score: 2.6434)

## 7. Unanswerable Questions

- **q21:** How do I connect FastAPI to an Elasticsearch cluster?
- **q22:** Is there an official Terraform module for deploying FastAPI?
- **q23:** How do I reset my company VPN password?
- **q24:** How many vacation days do new hires get?
- **q25:** Which cloud region does our production API run in?

These questions are excluded from Recall@K and MRR. Answer-generation abstention is evaluated separately.

## 8. Conclusion

Reranked achieved Recall@5 of 82.00% and MRR of 0.7050.
