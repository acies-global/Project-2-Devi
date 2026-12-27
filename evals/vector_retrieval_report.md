# RAG Retrieval Evaluation Report

**Retrieval method:** Vector

**Generated:** 2026-12-27T08:12:20+05:30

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

30 / 50 = 0.6000 (60.00%)

### Mean Reciprocal Rank (MRR)

MRR = 0.4070

### Average Retrieval Latency

1.7713 seconds per question.

Latency is measured around the retrieval call. It can include model initialization or other first-call overhead.

## 4. Overall Results

| Metric | Result |
|---|---:|
| Recall@5 | 60.00% |
| MRR | 0.4070 |
| Successful retrievals | 30/50 |
| Failed retrievals | 20 |
| Average latency | 1.7713 seconds |

## 5. Per-Question Results

### q01

**Question:** How do I return an HTTP error such as 404 to the client?

**Expected answer:** Raise an HTTPException.

**Expected source:** `tutorial/handling-errors.md`

**Expected evidence:** To return HTTP responses with errors to the client you use `HTTPException`.

**First relevant rank:** 4

**Reciprocal rank:** 0.2500

**Retrieval latency:** 10.4662 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/handling-errors.md#0` | `tutorial/handling-errors.md` | 0.7224 | No |
| 2 | `tutorial/response-status-code.md#2` | `tutorial/response-status-code.md` | 0.6812 | No |
| 3 | `tutorial/handling-errors.md#2` | `tutorial/handling-errors.md` | 0.5680 | No |
| 4 | `tutorial/handling-errors.md#1` | `tutorial/handling-errors.md` | 0.5043 | Yes |
| 5 | `tutorial/frontend.md#3` | `tutorial/frontend.md` | 0.4814 | No |

### q02

**Question:** What package must I install before my endpoint can receive uploaded files?

**Expected answer:** python-multipart.

**Expected source:** `tutorial/request-files.md`

**Expected evidence:** To receive uploaded files, first install [`python-multipart`]

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4801 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/request-files.md#0` | `tutorial/request-files.md` | 0.4947 | Yes |
| 2 | `tutorial/static-files.md#0` | `tutorial/static-files.md` | 0.4101 | No |
| 3 | `tutorial/request-files.md#6` | `tutorial/request-files.md` | 0.4074 | No |
| 4 | `release-notes.md#608` | `release-notes.md` | 0.4032 | No |
| 5 | `advanced/custom-response.md#11` | `advanced/custom-response.md` | 0.4017 | No |

### q03

**Question:** How can I serve static files such as images from a directory?

**Expected answer:** Use StaticFiles.

**Expected source:** `tutorial/static-files.md`

**Expected evidence:** You can serve static files automatically from a directory using `StaticFiles`.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.5568 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/static-files.md#0` | `tutorial/static-files.md` | 0.7179 | Yes |
| 2 | `tutorial/static-files.md#1` | `tutorial/static-files.md` | 0.5433 | No |
| 3 | `how-to/custom-docs-ui-assets.md#6` | `how-to/custom-docs-ui-assets.md` | 0.5323 | No |
| 4 | `reference/staticfiles.md#0` | `reference/staticfiles.md` | 0.5281 | No |
| 5 | `how-to/custom-docs-ui-assets.md#8` | `how-to/custom-docs-ui-assets.md` | 0.5248 | No |

### q04

**Question:** Which decorator do I use to create a middleware?

**Expected answer:** @app.middleware("http") on top of a function.

**Expected source:** `tutorial/middleware.md`

**Expected evidence:** To create a middleware you use the decorator `@app.middleware("http")` on top of a function.

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 1.9367 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `advanced/middleware.md#2` | `advanced/middleware.md` | 0.5282 | No |
| 2 | `tutorial/middleware.md#1` | `tutorial/middleware.md` | 0.5217 | Yes |
| 3 | `tutorial/middleware.md#3` | `tutorial/middleware.md` | 0.5151 | No |
| 4 | `advanced/middleware.md#0` | `advanced/middleware.md` | 0.4889 | No |
| 5 | `reference/middleware.md#0` | `reference/middleware.md` | 0.4131 | No |

### q05

**Question:** How do I split path operations across several modules in a bigger application?

**Expected answer:** Use APIRouter in each module.

**Expected source:** `tutorial/bigger-applications.md`

**Expected evidence:** You can create the *path operations* for that module using `APIRouter`.

**First relevant rank:** 3

**Reciprocal rank:** 0.3333

**Retrieval latency:** 1.4159 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/bigger-applications.md#7` | `tutorial/bigger-applications.md` | 0.6771 | No |
| 2 | `tutorial/bigger-applications.md#10` | `tutorial/bigger-applications.md` | 0.6608 | No |
| 3 | `tutorial/bigger-applications.md#4` | `tutorial/bigger-applications.md` | 0.6439 | Yes |
| 4 | `tutorial/dependencies/dependencies-in-path-operation-decorators.md#3` | `tutorial/dependencies/dependencies-in-path-operation-decorators.md` | 0.6243 | No |
| 5 | `tutorial/bigger-applications.md#8` | `tutorial/bigger-applications.md` | 0.6198 | No |

### q06

**Question:** How can I start the server from inside my Python file so I can use a debugger?

**Expected answer:** Call uvicorn.run(app, host="0.0.0.0", port=8000) under if __name__ == "__main__".

**Expected source:** `tutorial/debugging.md`

**Expected evidence:** uvicorn.run(app, host="0.0.0.0", port=8000)

**First relevant rank:** 3

**Reciprocal rank:** 0.3333

**Retrieval latency:** 1.6342 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/debugging.md#3` | `tutorial/debugging.md` | 0.5623 | No |
| 2 | `deployment/manually.md#4` | `deployment/manually.md` | 0.4959 | No |
| 3 | `tutorial/debugging.md#2` | `tutorial/debugging.md` | 0.4887 | Yes |
| 4 | `tutorial/security/first-steps.md#1` | `tutorial/security/first-steps.md` | 0.4427 | No |
| 5 | `tutorial/debugging.md#1` | `tutorial/debugging.md` | 0.4400 | No |

### q07

**Question:** How do I require a numeric path parameter to be at least 1?

**Expected answer:** Declare it with ge=1 (greater than or equal).

**Expected source:** `tutorial/path-params-numeric-validations.md`

**Expected evidence:** with `ge=1`, `item_id` will need to be an integer number

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 1.3451 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/path-params-numeric-validations.md#1` | `tutorial/path-params-numeric-validations.md` | 0.5710 | No |
| 2 | `tutorial/path-params-numeric-validations.md#4` | `tutorial/path-params-numeric-validations.md` | 0.5666 | Yes |
| 3 | `tutorial/path-params-numeric-validations.md#5` | `tutorial/path-params-numeric-validations.md` | 0.5025 | No |
| 4 | `tutorial/query-params.md#5` | `tutorial/query-params.md` | 0.4915 | No |
| 5 | `tutorial/path-params-numeric-validations.md#2` | `tutorial/path-params-numeric-validations.md` | 0.4585 | No |

### q08

**Question:** Which library does the SQL databases tutorial use, and what is it built on?

**Expected answer:** SQLModel, built on SQLAlchemy and Pydantic.

**Expected source:** `tutorial/sql-databases.md`

**Expected evidence:** **SQLModel** is built on top of [SQLAlchemy](https://www.sqlalchemy.org/) and Pydantic.

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 1.2596 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/sql-databases.md#1` | `tutorial/sql-databases.md` | 0.6493 | No |
| 2 | `tutorial/sql-databases.md#0` | `tutorial/sql-databases.md` | 0.6122 | Yes |
| 3 | `tutorial/sql-databases.md#21` | `tutorial/sql-databases.md` | 0.5677 | No |
| 4 | `how-to/testing-database.md#0` | `how-to/testing-database.md` | 0.5194 | No |
| 5 | `release-notes.md#610` | `release-notes.md` | 0.4882 | No |

### q09

**Question:** Which class handles OAuth2 password flow with a bearer token?

**Expected answer:** OAuth2PasswordBearer.

**Expected source:** `tutorial/security/first-steps.md`

**Expected evidence:** We do that using the `OAuth2PasswordBearer` class.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.3550 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/first-steps.md#6` | `tutorial/security/first-steps.md` | 0.6706 | Yes |
| 2 | `tutorial/security/first-steps.md#4` | `tutorial/security/first-steps.md` | 0.5948 | No |
| 3 | `tutorial/security/simple-oauth2.md#4` | `tutorial/security/simple-oauth2.md` | 0.5946 | No |
| 4 | `tutorial/security/simple-oauth2.md#3` | `tutorial/security/simple-oauth2.md` | 0.5932 | No |
| 5 | `tutorial/security/simple-oauth2.md#10` | `tutorial/security/simple-oauth2.md` | 0.5810 | No |

### q10

**Question:** Where can I see the raw OpenAPI schema my app generates?

**Expected answer:** At /openapi.json, for example http://127.0.0.1:8000/openapi.json.

**Expected source:** `tutorial/first-steps.md`

**Expected evidence:** You can see it directly at: [http://127.0.0.1:8000/openapi.json]

**Retrieval result:** Failed

**Retrieval latency:** 1.2513 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/first-steps.md#5` | `tutorial/first-steps.md` | 0.7664 | No |
| 2 | `tutorial/first-steps.md#6` | `tutorial/first-steps.md` | 0.6991 | No |
| 3 | `how-to/general.md#4` | `how-to/general.md` | 0.6872 | No |
| 4 | `how-to/extending-openapi.md#1` | `how-to/extending-openapi.md` | 0.6868 | No |
| 5 | `advanced/path-operation-advanced-configuration.md#4` | `advanced/path-operation-advanced-configuration.md` | 0.6660 | No |

### q11

**Question:** What is the URL of the alternative documentation page?

**Expected answer:** /redoc, served by ReDoc.

**Expected source:** `tutorial/first-steps.md`

**Expected evidence:** And now, go to [http://127.0.0.1:8000/redoc]

**Retrieval result:** Failed

**Retrieval latency:** 1.2993 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/metadata.md#8` | `tutorial/metadata.md` | 0.4674 | No |
| 2 | `index.md#12` | `index.md` | 0.4130 | No |
| 3 | `tutorial/path-params.md#4` | `tutorial/path-params.md` | 0.4115 | No |
| 4 | `how-to/general.md#5` | `how-to/general.md` | 0.4031 | No |
| 5 | `alternatives.md#2` | `alternatives.md` | 0.4006 | No |

### q12

**Question:** How do I convert a Pydantic model into JSON-compatible data, for example to store it in a database?

**Expected answer:** Use the jsonable_encoder() function.

**Expected source:** `tutorial/encoder.md`

**Expected evidence:** provides a `jsonable_encoder()` function

**Retrieval result:** Failed

**Retrieval latency:** 1.2386 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `advanced/json-base64-bytes.md#2` | `advanced/json-base64-bytes.md` | 0.7169 | No |
| 2 | `tutorial/first-steps.md#18` | `tutorial/first-steps.md` | 0.7109 | No |
| 3 | `tutorial/schema-extra-example.md#1` | `tutorial/schema-extra-example.md` | 0.7092 | No |
| 4 | `tutorial/encoder.md#1` | `tutorial/encoder.md` | 0.6970 | No |
| 5 | `release-notes.md#533` | `release-notes.md` | 0.6852 | No |

### q13

**Question:** Do I set the response status_code on the decorator or on the function?

**Expected answer:** On the decorator, for example @app.post(..., status_code=201).

**Expected source:** `tutorial/response-status-code.md`

**Expected evidence:** Notice that `status_code` is a parameter of the "decorator" method

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.3970 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/response-status-code.md#0` | `tutorial/response-status-code.md` | 0.5716 | Yes |
| 2 | `advanced/response-change-status-code.md#0` | `advanced/response-change-status-code.md` | 0.5565 | No |
| 3 | `advanced/response-change-status-code.md#1` | `advanced/response-change-status-code.md` | 0.5275 | No |
| 4 | `tutorial/response-status-code.md#1` | `tutorial/response-status-code.md` | 0.5040 | No |
| 5 | `advanced/additional-status-codes.md#1` | `advanced/additional-status-codes.md` | 0.4794 | No |

### q14

**Question:** What do I need to install to use TestClient?

**Expected answer:** httpx.

**Expected source:** `tutorial/testing.md`

**Expected evidence:** To use `TestClient`, first install [`httpx`]

**First relevant rank:** 5

**Reciprocal rank:** 0.2000

**Retrieval latency:** 1.9029 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `advanced/testing-websockets.md#0` | `advanced/testing-websockets.md` | 0.4467 | No |
| 2 | `release-notes.md#418` | `release-notes.md` | 0.4356 | No |
| 3 | `reference/testclient.md#0` | `reference/testclient.md` | 0.4125 | No |
| 4 | `release-notes.md#419` | `release-notes.md` | 0.3873 | No |
| 5 | `tutorial/testing.md#1` | `tutorial/testing.md` | 0.3732 | Yes |

### q15

**Question:** How do I run some work after the response has been sent, such as sending an email?

**Expected answer:** Add a BackgroundTasks parameter to the path operation function and add tasks to it.

**Expected source:** `tutorial/background-tasks.md`

**Expected evidence:** First, import `BackgroundTasks` and define a parameter in your *path operation function*

**First relevant rank:** 5

**Reciprocal rank:** 0.2000

**Retrieval latency:** 1.6915 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/background-tasks.md#0` | `tutorial/background-tasks.md` | 0.7236 | No |
| 2 | `reference/background.md#0` | `reference/background.md` | 0.5417 | No |
| 3 | `tutorial/middleware.md#2` | `tutorial/middleware.md` | 0.5028 | No |
| 4 | `tutorial/background-tasks.md#2` | `tutorial/background-tasks.md` | 0.4791 | No |
| 5 | `tutorial/background-tasks.md#1` | `tutorial/background-tasks.md` | 0.4623 | Yes |

### q16

**Question:** Can I set allow_origins to ['*'] when allow_credentials is True?

**Expected answer:** No; with credentials allowed, origins, methods and headers must be listed explicitly.

**Expected source:** `tutorial/cors.md`

**Expected evidence:** None of `allow_origins`, `allow_methods` and `allow_headers` can be set to `['*']` if `allow_credentials` is set to `True`.

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 1.3180 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/cors.md#2` | `tutorial/cors.md` | 0.5838 | No |
| 2 | `tutorial/cors.md#4` | `tutorial/cors.md` | 0.5763 | Yes |
| 3 | `tutorial/cors.md#5` | `tutorial/cors.md` | 0.5286 | Yes |
| 4 | `advanced/security/http-basic-auth.md#2` | `advanced/security/http-basic-auth.md` | 0.4333 | No |
| 5 | `advanced/security/oauth2-scopes.md#4` | `advanced/security/oauth2-scopes.md` | 0.4203 | No |

### q17

**Question:** How do I limit a query parameter to at most 50 characters?

**Expected answer:** Use Query(max_length=50) inside Annotated.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** set the parameter `max_length` to `50`

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.2494 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 0.5742 | Yes |
| 2 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.4627 | No |
| 3 | `tutorial/query-params.md#3` | `tutorial/query-params.md` | 0.4596 | No |
| 4 | `tutorial/query-params.md#5` | `tutorial/query-params.md` | 0.4541 | No |
| 5 | `tutorial/query-params-str-validations.md#5` | `tutorial/query-params-str-validations.md` | 0.4424 | No |

### q18

**Question:** What command runs my app in development mode if I give it a file path?

**Expected answer:** fastapi dev main.py (the CLI guesses the app object).

**Expected source:** `tutorial/first-steps.md`

**Expected evidence:** pass the file path to the `fastapi dev` command

**Retrieval result:** Failed

**Retrieval latency:** 1.2761 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/frontend.md#1` | `tutorial/frontend.md` | 0.4439 | No |
| 2 | `tutorial/frontend.md#5` | `tutorial/frontend.md` | 0.4245 | No |
| 3 | `tutorial/frontend.md#0` | `tutorial/frontend.md` | 0.4170 | No |
| 4 | `tutorial/static-files.md#0` | `tutorial/static-files.md` | 0.4139 | No |
| 5 | `tutorial/frontend.md#4` | `tutorial/frontend.md` | 0.3926 | No |

### q19

**Question:** How do I declare a dependency in a path operation function?

**Expected answer:** Use Depends with a new parameter.

**Expected source:** `tutorial/dependencies/index.md`

**Expected evidence:** use `Depends` with a new parameter

**First relevant rank:** 5

**Reciprocal rank:** 0.2000

**Retrieval latency:** 1.3800 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/dependencies/dependencies-in-path-operation-decorators.md#0` | `tutorial/dependencies/dependencies-in-path-operation-decorators.md` | 0.7867 | No |
| 2 | `tutorial/dependencies/dependencies-in-path-operation-decorators.md#1` | `tutorial/dependencies/dependencies-in-path-operation-decorators.md` | 0.6304 | No |
| 3 | `tutorial/dependencies/dependencies-in-path-operation-decorators.md#2` | `tutorial/dependencies/dependencies-in-path-operation-decorators.md` | 0.6142 | No |
| 4 | `tutorial/dependencies/index.md#4` | `tutorial/dependencies/index.md` | 0.5896 | No |
| 5 | `tutorial/dependencies/index.md#3` | `tutorial/dependencies/index.md` | 0.5582 | Yes |

### q20

**Question:** Where are the interactive API docs when running locally?

**Expected answer:** http://127.0.0.1:8000/docs

**Expected source:** `tutorial/first-steps.md`

**Expected evidence:** Now go to [http://127.0.0.1:8000/docs]

**Retrieval result:** Failed

**Retrieval latency:** 1.2922 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `index.md#12` | `index.md` | 0.5556 | No |
| 2 | `features.md#1` | `features.md` | 0.5469 | No |
| 3 | `tutorial/first-steps.md#8` | `tutorial/first-steps.md` | 0.5349 | No |
| 4 | `tutorial/first-steps.md#4` | `tutorial/first-steps.md` | 0.5313 | No |
| 5 | `tutorial/path-params.md#4` | `tutorial/path-params.md` | 0.5170 | No |

### q26

**Question:** What should the token endpoint return?

**Expected answer:** A JSON object.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** The response of the `token` endpoint must be a JSON object.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.8650 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/simple-oauth2.md#10` | `tutorial/security/simple-oauth2.md` | 0.4664 | Yes |
| 2 | `advanced/security/oauth2-scopes.md#5` | `advanced/security/oauth2-scopes.md` | 0.4342 | No |
| 3 | `tutorial/security/first-steps.md#7` | `tutorial/security/first-steps.md` | 0.4310 | No |
| 4 | `tutorial/security/first-steps.md#5` | `tutorial/security/first-steps.md` | 0.4238 | No |
| 5 | `advanced/security/oauth2-scopes.md#11` | `advanced/security/oauth2-scopes.md` | 0.4106 | No |

### q27

**Question:** What should the token_type be when using Bearer tokens?

**Expected answer:** The token type should be bearer.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** In our case, as we are using "Bearer" tokens, the token type should be "`bearer`".

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.3920 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/simple-oauth2.md#10` | `tutorial/security/simple-oauth2.md` | 0.5223 | Yes |
| 2 | `tutorial/security/simple-oauth2.md#11` | `tutorial/security/simple-oauth2.md` | 0.4510 | No |
| 3 | `tutorial/security/oauth2-jwt.md#1` | `tutorial/security/oauth2-jwt.md` | 0.4426 | No |
| 4 | `tutorial/security/first-steps.md#6` | `tutorial/security/first-steps.md` | 0.4121 | No |
| 5 | `tutorial/security/first-steps.md#7` | `tutorial/security/first-steps.md` | 0.4090 | No |

### q28

**Question:** Which field should contain the access token in the token response?

**Expected answer:** The access_token field should contain a string with the access token.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** And it should have an `access_token`, with a string containing our access token.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.3135 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/simple-oauth2.md#10` | `tutorial/security/simple-oauth2.md` | 0.4798 | Yes |
| 2 | `tutorial/security/simple-oauth2.md#1` | `tutorial/security/simple-oauth2.md` | 0.4674 | No |
| 3 | `tutorial/security/first-steps.md#7` | `tutorial/security/first-steps.md` | 0.4611 | No |
| 4 | `advanced/security/oauth2-scopes.md#5` | `advanced/security/oauth2-scopes.md` | 0.4508 | No |
| 5 | `tutorial/security/oauth2-jwt.md#1` | `tutorial/security/oauth2-jwt.md` | 0.4448 | No |

### q29

**Question:** Why should an application avoid storing plaintext passwords?

**Expected answer:** It should use password hashing instead of storing plaintext passwords.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** You should never save plaintext passwords, so, we'll use the (fake) password hashing system.

**Retrieval result:** Failed

**Retrieval latency:** 1.3837 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/simple-oauth2.md#8` | `tutorial/security/simple-oauth2.md` | 0.4543 | No |
| 2 | `tutorial/security/oauth2-jwt.md#4` | `tutorial/security/oauth2-jwt.md` | 0.4459 | No |
| 3 | `tutorial/extra-models.md#4` | `tutorial/extra-models.md` | 0.3731 | No |
| 4 | `tutorial/security/oauth2-jwt.md#6` | `tutorial/security/oauth2-jwt.md` | 0.3641 | No |
| 5 | `advanced/security/http-basic-auth.md#6` | `advanced/security/http-basic-auth.md` | 0.3599 | No |

### q30

**Question:** What does an attacker obtain if a database containing hashed passwords is stolen?

**Expected answer:** The attacker gets password hashes instead of plaintext passwords.

**Expected source:** `tutorial/security/simple-oauth2.md`

**Expected evidence:** If your database is stolen, the thief won't have your users' plaintext passwords, only the hashes.

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 1.3438 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/security/oauth2-jwt.md#4` | `tutorial/security/oauth2-jwt.md` | 0.5888 | No |
| 2 | `tutorial/security/simple-oauth2.md#8` | `tutorial/security/simple-oauth2.md` | 0.5771 | Yes |
| 3 | `tutorial/security/oauth2-jwt.md#7` | `tutorial/security/oauth2-jwt.md` | 0.3978 | No |
| 4 | `tutorial/extra-models.md#4` | `tutorial/extra-models.md` | 0.3866 | No |
| 5 | `tutorial/extra-models.md#0` | `tutorial/extra-models.md` | 0.3544 | No |

### q31

**Question:** What does FastAPI do with the output data when a response_model is declared?

**Expected answer:** FastAPI converts and filters the output data to match the response_model type declaration.

**Expected source:** `tutorial/response-model.md`

**Expected evidence:** FastAPI will use this `response_model` to do all the data documentation, validation, etc. and also to convert and filter the output data to its type declaration.

**Retrieval result:** Failed

**Retrieval latency:** 2.3818 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `advanced/response-headers.md#0` | `advanced/response-headers.md` | 0.7113 | No |
| 2 | `tutorial/response-model.md#4` | `tutorial/response-model.md` | 0.7044 | No |
| 3 | `advanced/response-change-status-code.md#1` | `advanced/response-change-status-code.md` | 0.7038 | No |
| 4 | `advanced/additional-status-codes.md#0` | `advanced/additional-status-codes.md` | 0.6979 | No |
| 5 | `advanced/custom-response.md#8` | `advanced/custom-response.md` | 0.6888 | No |

### q32

**Question:** How does FastAPI identify a function parameter as a query parameter?

**Expected answer:** Function parameters that are not part of the path parameters are automatically interpreted as query parameters.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** When you declare other function parameters that are not part of the path parameters, they are automatically interpreted as "query" parameters.

**Retrieval result:** Failed

**Retrieval latency:** 1.4468 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 0.7052 | No |
| 2 | `tutorial/body.md#6` | `tutorial/body.md` | 0.7047 | No |
| 3 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.6984 | No |
| 4 | `tutorial/query-params-str-validations.md#15` | `tutorial/query-params-str-validations.md` | 0.6490 | No |
| 5 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.6336 | No |

### q33

**Question:** What happens when a query parameter has a default value in FastAPI?

**Expected answer:** The query parameter becomes optional, and FastAPI uses the default value when the parameter is not provided in the URL.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** As query parameters are not a fixed part of a path, they can be optional and can have default values.

**Retrieval result:** Failed

**Retrieval latency:** 1.5133 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 0.7016 | No |
| 2 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.6989 | No |
| 3 | `tutorial/query-params-str-validations.md#15` | `tutorial/query-params-str-validations.md` | 0.6534 | No |
| 4 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 0.6196 | No |
| 5 | `tutorial/query-params-str-validations.md#7` | `tutorial/query-params-str-validations.md` | 0.6098 | No |

### q34

**Question:** What does FastAPI do when a request arrives and a dependency is declared using Depends?

**Expected answer:** FastAPI calls the dependency function with the correct parameters, gets its result, and assigns that result to the corresponding parameter in the path operation function.

**Expected source:** `tutorial/dependencies/index.md`

**Expected evidence:** Whenever a new request arrives, FastAPI will take care of: Calling your dependency ("dependable") function with the correct parameters. Get the result from your function. Assign that result to the parameter in your path operation function.

**Retrieval result:** Failed

**Retrieval latency:** 1.3526 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/dependencies/dependencies-with-yield.md#9` | `tutorial/dependencies/dependencies-with-yield.md` | 0.7088 | No |
| 2 | `advanced/advanced-dependencies.md#5` | `advanced/advanced-dependencies.md` | 0.6639 | No |
| 3 | `tutorial/dependencies/index.md#3` | `tutorial/dependencies/index.md` | 0.6552 | No |
| 4 | `tutorial/dependencies/index.md#4` | `tutorial/dependencies/index.md` | 0.6546 | No |
| 5 | `advanced/advanced-dependencies.md#2` | `advanced/advanced-dependencies.md` | 0.6391 | No |

### q35

**Question:** Why can a path parameter declared with Path not have a default value?

**Expected answer:** A path parameter is always required because it must be part of the URL path.

**Expected source:** `tutorial/path-params-numeric-validations.md`

**Expected evidence:** A path parameter is always required because it has to be part of the URL path. Adding `None` to its type does not make it optional. A parameter declared with `Path` cannot have a default value.

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 1.9878 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/path-params.md#7` | `tutorial/path-params.md` | 0.4981 | No |
| 2 | `tutorial/path-params-numeric-validations.md#1` | `tutorial/path-params-numeric-validations.md` | 0.4954 | Yes |
| 3 | `tutorial/path-params.md#12` | `tutorial/path-params.md` | 0.4875 | No |
| 4 | `release-notes.md#454` | `release-notes.md` | 0.4590 | No |
| 5 | `tutorial/dependencies/dependencies-in-path-operation-decorators.md#0` | `tutorial/dependencies/dependencies-in-path-operation-decorators.md` | 0.4425 | No |

### q36

**Question:** What happens when an invalid boolean value is provided for a boolean query parameter?

**Expected answer:** FastAPI returns a 422 validation error when the value is empty or unrecognized.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** An empty value (`?short=`) or an unrecognized value (for example, `?short=maybe`) produces a `422` validation error.

**Retrieval result:** Failed

**Retrieval latency:** 1.4035 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#10` | `tutorial/query-params-str-validations.md` | 0.4972 | No |
| 2 | `tutorial/query-params-str-validations.md#11` | `tutorial/query-params-str-validations.md` | 0.4767 | No |
| 3 | `tutorial/query-params-str-validations.md#12` | `tutorial/query-params-str-validations.md` | 0.4560 | No |
| 4 | `tutorial/query-params-str-validations.md#5` | `tutorial/query-params-str-validations.md` | 0.4339 | No |
| 5 | `tutorial/query-params.md#0` | `tutorial/query-params.md` | 0.4187 | No |

### q37

**Question:** How does FastAPI convert a query parameter declared with a Python type annotation?

**Expected answer:** FastAPI converts the incoming string value to the declared Python type and validates it.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** But when you declare them with Python types (in the example above, as `int`), they are converted to that type and validated against it.

**Retrieval result:** Failed

**Retrieval latency:** 1.3431 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#2` | `tutorial/query-params-str-validations.md` | 0.7650 | No |
| 2 | `tutorial/query-params-str-validations.md#1` | `tutorial/query-params-str-validations.md` | 0.7117 | No |
| 3 | `tutorial/query-params-str-validations.md#7` | `tutorial/query-params-str-validations.md` | 0.7019 | No |
| 4 | `tutorial/path-params-numeric-validations.md#0` | `tutorial/path-params-numeric-validations.md` | 0.6877 | No |
| 5 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.6583 | No |

### q38

**Question:** How can you make a query parameter optional without assigning it a specific value?

**Expected answer:** Set its default value to None.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** The same way, you can declare optional query parameters, by setting their default to `None`:

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4008 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.7018 | Yes |
| 2 | `tutorial/query-params-str-validations.md#10` | `tutorial/query-params-str-validations.md` | 0.6975 | No |
| 3 | `tutorial/query-params.md#5` | `tutorial/query-params.md` | 0.6571 | No |
| 4 | `tutorial/query-params-str-validations.md#11` | `tutorial/query-params-str-validations.md` | 0.6180 | No |
| 5 | `tutorial/query-params-str-validations.md#12` | `tutorial/query-params-str-validations.md` | 0.5940 | No |

### q39

**Question:** How can you make a query parameter required in FastAPI?

**Expected answer:** Do not declare a default value for the query parameter.

**Expected source:** `tutorial/query-params.md`

**Expected evidence:** But when you want to make a query parameter required, you can just not declare any default value:

**Retrieval result:** Failed

**Retrieval latency:** 1.2938 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.7939 | No |
| 2 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 0.7741 | No |
| 3 | `tutorial/query-params-str-validations.md#15` | `tutorial/query-params-str-validations.md` | 0.7511 | No |
| 4 | `release-notes.md#452` | `release-notes.md` | 0.6886 | No |
| 5 | `tutorial/query-params-str-validations.md#1` | `tutorial/query-params-str-validations.md` | 0.6835 | No |

### q40

**Question:** What happens when a path parameter declared as an integer receives a non-integer string?

**Expected answer:** FastAPI returns a validation error because the supplied value cannot be parsed as an integer.

**Expected source:** `tutorial/path-params.md`

**Expected evidence:** because the path parameter `item_id` had a value of `"foo"`, which is not an `int`.

**Retrieval result:** Failed

**Retrieval latency:** 1.3211 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params.md#0` | `tutorial/query-params.md` | 0.4013 | No |
| 2 | `tutorial/path-params.md#1` | `tutorial/path-params.md` | 0.3990 | No |
| 3 | `tutorial/path-params.md#7` | `tutorial/path-params.md` | 0.3970 | No |
| 4 | `tutorial/path-params.md#12` | `tutorial/path-params.md` | 0.3894 | No |
| 5 | `tutorial/path-params-numeric-validations.md#1` | `tutorial/path-params-numeric-validations.md` | 0.3841 | No |

### q41

**Question:** How can you prevent clients from sending extra query parameters in FastAPI?

**Expected answer:** Use Pydantic model configuration with extra set to forbid.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** You can use Pydantic's model configuration to `forbid` any `extra` fields:

**Retrieval result:** Failed

**Retrieval latency:** 1.4966 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.6716 | No |
| 2 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 0.6681 | No |
| 3 | `tutorial/query-params-str-validations.md#15` | `tutorial/query-params-str-validations.md` | 0.6436 | No |
| 4 | `tutorial/header-param-models.md#5` | `tutorial/header-param-models.md` | 0.6401 | No |
| 5 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 0.6373 | No |

### q42

**Question:** What happens when a client sends an extra query parameter that is forbidden?

**Expected answer:** FastAPI returns an error response indicating that the extra query parameter is not allowed.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** If a client tries to send some **extra** data in the **query parameters**, they will receive an **error** response.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4689 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#2` | `tutorial/query-param-models.md` | 0.5603 | Yes |
| 2 | `tutorial/query-params.md#0` | `tutorial/query-params.md` | 0.5245 | No |
| 3 | `tutorial/query-params.md#1` | `tutorial/query-params.md` | 0.4960 | No |
| 4 | `tutorial/query-params-str-validations.md#12` | `tutorial/query-params-str-validations.md` | 0.4815 | No |
| 5 | `tutorial/query-params.md#3` | `tutorial/query-params.md` | 0.4767 | No |

### q43

**Question:** Can multiple query parameter models be declared in a FastAPI endpoint?

**Expected answer:** Yes, multiple query parameter models can be declared and combined with individual query parameters or dependencies.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** You can declare multiple query parameter models, and combine them with individual query parameters or dependencies.

**Retrieval result:** Failed

**Retrieval latency:** 1.7352 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 0.8061 | No |
| 2 | `tutorial/query-param-models.md#1` | `tutorial/query-param-models.md` | 0.6904 | No |
| 3 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 0.6781 | No |
| 4 | `tutorial/body.md#6` | `tutorial/body.md` | 0.6712 | No |
| 5 | `tutorial/header-param-models.md#5` | `tutorial/header-param-models.md` | 0.6686 | No |

### q44

**Question:** How are query parameters handled when multiple parameter models are combined?

**Expected answer:** The request parameters remain at the same level, and each model validates its parameters independently.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** The request parameters stay at the same level.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.4636 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#3` | `tutorial/query-param-models.md` | 0.7113 | Yes |
| 2 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 0.6144 | No |
| 3 | `tutorial/header-param-models.md#4` | `tutorial/header-param-models.md` | 0.6075 | No |
| 4 | `tutorial/cookie-param-models.md#5` | `tutorial/cookie-param-models.md` | 0.5759 | No |
| 5 | `tutorial/body-multiple-params.md#4` | `tutorial/body-multiple-params.md` | 0.5502 | No |

### q45

**Question:** What happens when two query parameter models share the same parameter name or alias?

**Expected answer:** Each model validates that request parameter independently.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** If models share a parameter name or alias, each model validates that request parameter independently.

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.6671 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-param-models.md#3` | `tutorial/query-param-models.md` | 0.6040 | Yes |
| 2 | `tutorial/header-param-models.md#4` | `tutorial/header-param-models.md` | 0.5660 | No |
| 3 | `tutorial/query-params-str-validations.md#17` | `tutorial/query-params-str-validations.md` | 0.5446 | No |
| 4 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 0.5088 | No |
| 5 | `release-notes.md#19` | `release-notes.md` | 0.4500 | No |

### q46

**Question:** How can you make a query parameter model optional in FastAPI?

**Expected answer:** Declare the model with | None and provide a default value of None.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** Declare a query parameter model with `| None` and a default of `None` to make the group optional.

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 2.8455 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.8041 | No |
| 2 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 0.7471 | Yes |
| 3 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 0.7277 | No |
| 4 | `tutorial/header-param-models.md#5` | `tutorial/header-param-models.md` | 0.7148 | No |
| 5 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 0.6958 | No |

### q47

**Question:** What happens if only one field of an optional date range query parameter model is provided?

**Expected answer:** FastAPI validates the model and requires both fields if either field is provided.

**Expected source:** `tutorial/query-param-models.md`

**Expected evidence:** If either is sent, FastAPI validates the model and requires both fields.

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 1.3678 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#10` | `tutorial/query-params-str-validations.md` | 0.5222 | No |
| 2 | `tutorial/query-param-models.md#4` | `tutorial/query-param-models.md` | 0.5093 | Yes |
| 3 | `tutorial/query-param-models.md#3` | `tutorial/query-param-models.md` | 0.4837 | No |
| 4 | `release-notes.md#10` | `release-notes.md` | 0.4545 | No |
| 5 | `tutorial/query-params-str-validations.md#11` | `tutorial/query-params-str-validations.md` | 0.4534 | No |

### q48

**Question:** Why does FastAPI consider a query parameter optional when its default value is None?

**Expected answer:** The default value None tells FastAPI that the parameter is not required.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** FastAPI will know that the value of `q` is not required because of the default value `= None`.

**First relevant rank:** 2

**Reciprocal rank:** 0.5000

**Retrieval latency:** 1.9874 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.7806 | No |
| 2 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 0.7188 | Yes |
| 3 | `tutorial/query-params-str-validations.md#15` | `tutorial/query-params-str-validations.md` | 0.6314 | No |
| 4 | `tutorial/query-params-str-validations.md#7` | `tutorial/query-params-str-validations.md` | 0.6255 | No |
| 5 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 0.6220 | No |

### q49

**Question:** Which Python imports are needed to add additional query parameter validation using Annotated?

**Expected answer:** Import Query from fastapi and Annotated from typing.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** * `Query` from `fastapi`
* `Annotated` from `typing`

**Retrieval result:** Failed

**Retrieval latency:** 1.5225 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#8` | `tutorial/query-params-str-validations.md` | 0.7708 | No |
| 2 | `tutorial/query-params-str-validations.md#7` | `tutorial/query-params-str-validations.md` | 0.7033 | No |
| 3 | `tutorial/query-params-str-validations.md#6` | `tutorial/query-params-str-validations.md` | 0.6913 | No |
| 4 | `tutorial/path-params-numeric-validations.md#2` | `tutorial/path-params-numeric-validations.md` | 0.6735 | No |
| 5 | `tutorial/query-params-str-validations.md#11` | `tutorial/query-params-str-validations.md` | 0.6720 | No |

### q50

**Question:** How can you restrict an optional query parameter to a maximum length of 50 characters?

**Expected answer:** Use Annotated with Query(max_length=50) and give the parameter a default value of None.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** add `Query` inside of `Annotated`, and set the parameter `max_length` to `50`:

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 1.5399 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 0.6206 | Yes |
| 2 | `tutorial/query-params-str-validations.md#10` | `tutorial/query-params-str-validations.md` | 0.5183 | No |
| 3 | `tutorial/query-params-str-validations.md#5` | `tutorial/query-params-str-validations.md` | 0.5015 | No |
| 4 | `tutorial/query-params-str-validations.md#12` | `tutorial/query-params-str-validations.md` | 0.4987 | No |
| 5 | `tutorial/query-params.md#5` | `tutorial/query-params.md` | 0.4820 | No |

### q51

**Question:** What are the benefits of using Annotated for FastAPI query parameter validation?

**Expected answer:** It provides validation, clear error messages, and documents the parameter in the OpenAPI schema.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** * **Validate** the data making sure that the max length is 50 characters
* Show a **clear error** for the client when the data is not valid
* **Document** the parameter in the OpenAPI schema

**First relevant rank:** 1

**Reciprocal rank:** 1.0000

**Retrieval latency:** 2.9006 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#3` | `tutorial/query-params-str-validations.md` | 0.7120 | Yes |
| 2 | `tutorial/query-params-str-validations.md#7` | `tutorial/query-params-str-validations.md` | 0.7066 | No |
| 3 | `tutorial/query-params-str-validations.md#1` | `tutorial/query-params-str-validations.md` | 0.7058 | No |
| 4 | `tutorial/query-params-str-validations.md#2` | `tutorial/query-params-str-validations.md` | 0.6862 | No |
| 5 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 0.6851 | No |

### q52

**Question:** How do you declare a query parameter that accepts multiple values in FastAPI?

**Expected answer:** Use Query explicitly and declare the parameter with a list type, such as list[str].

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** When you define a query parameter explicitly with `Query` you can also declare it to receive a list of values

**Retrieval result:** Failed

**Retrieval latency:** 2.6529 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params-str-validations.md#15` | `tutorial/query-params-str-validations.md` | 0.7830 | No |
| 2 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.7197 | No |
| 3 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 0.6845 | No |
| 4 | `tutorial/query-param-models.md#0` | `tutorial/query-param-models.md` | 0.6660 | No |
| 5 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.6443 | No |

### q53

**Question:** What is the difference between using list and list[int] as a query parameter type?

**Expected answer:** list[int] validates that the list contains integers, whereas list alone does not validate the contents.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** But `list` alone wouldn't.

**First relevant rank:** 3

**Reciprocal rank:** 0.3333

**Retrieval latency:** 1.5501 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params.md#0` | `tutorial/query-params.md` | 0.4989 | No |
| 2 | `python-types.md#7` | `python-types.md` | 0.4765 | No |
| 3 | `tutorial/query-params-str-validations.md#15` | `tutorial/query-params-str-validations.md` | 0.4738 | Yes |
| 4 | `tutorial/body-nested-models.md#1` | `tutorial/body-nested-models.md` | 0.4653 | No |
| 5 | `tutorial/query-params-str-validations.md#17` | `tutorial/query-params-str-validations.md` | 0.4430 | No |

### q54

**Question:** How can you mark a query parameter as deprecated in FastAPI?

**Expected answer:** Pass deprecated=True to Query.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** Then pass the parameter `deprecated=True` to `Query`:

**Retrieval result:** Failed

**Retrieval latency:** 1.4723 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.6928 | No |
| 2 | `tutorial/query-params-str-validations.md#0` | `tutorial/query-params-str-validations.md` | 0.6758 | No |
| 3 | `tutorial/query-params-str-validations.md#4` | `tutorial/query-params-str-validations.md` | 0.6444 | No |
| 4 | `tutorial/query-params-str-validations.md#15` | `tutorial/query-params-str-validations.md` | 0.6311 | No |
| 5 | `release-notes.md#12` | `release-notes.md` | 0.6300 | No |

### q55

**Question:** Can FastAPI query parameters contain an explicit null value like JSON request bodies?

**Expected answer:** No. Query parameters are received as strings, so values such as None or null are sent as strings. JSON request bodies can contain an explicit null value.

**Expected source:** `tutorial/query-params-str-validations.md`

**Expected evidence:** JSON request bodies, unlike query parameters, can contain an explicit `null` value.

**Retrieval result:** Failed

**Retrieval latency:** 1.4044 seconds

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `release-notes.md#30` | `release-notes.md` | 0.7109 | No |
| 2 | `tutorial/body.md#6` | `tutorial/body.md` | 0.6488 | No |
| 3 | `tutorial/query-params.md#2` | `tutorial/query-params.md` | 0.6416 | No |
| 4 | `tutorial/body-multiple-params.md#3` | `tutorial/body-multiple-params.md` | 0.6320 | No |
| 5 | `advanced/using-request-directly.md#1` | `advanced/using-request-directly.md` | 0.6303 | No |

## 6. Retrieval Failure Analysis

20 answerable questions did not retrieve a relevant chunk in the top 5.

### q10

**Question:** Where can I see the raw OpenAPI schema my app generates?

**Expected source:** `tutorial/first-steps.md`

**Retrieved sources:**

- `tutorial/first-steps.md` (tutorial/first-steps.md#5, score: 0.7664)
- `tutorial/first-steps.md` (tutorial/first-steps.md#6, score: 0.6991)
- `how-to/general.md` (how-to/general.md#4, score: 0.6872)
- `how-to/extending-openapi.md` (how-to/extending-openapi.md#1, score: 0.6868)
- `advanced/path-operation-advanced-configuration.md` (advanced/path-operation-advanced-configuration.md#4, score: 0.6660)

### q11

**Question:** What is the URL of the alternative documentation page?

**Expected source:** `tutorial/first-steps.md`

**Retrieved sources:**

- `tutorial/metadata.md` (tutorial/metadata.md#8, score: 0.4674)
- `index.md` (index.md#12, score: 0.4130)
- `tutorial/path-params.md` (tutorial/path-params.md#4, score: 0.4115)
- `how-to/general.md` (how-to/general.md#5, score: 0.4031)
- `alternatives.md` (alternatives.md#2, score: 0.4006)

### q12

**Question:** How do I convert a Pydantic model into JSON-compatible data, for example to store it in a database?

**Expected source:** `tutorial/encoder.md`

**Retrieved sources:**

- `advanced/json-base64-bytes.md` (advanced/json-base64-bytes.md#2, score: 0.7169)
- `tutorial/first-steps.md` (tutorial/first-steps.md#18, score: 0.7109)
- `tutorial/schema-extra-example.md` (tutorial/schema-extra-example.md#1, score: 0.7092)
- `tutorial/encoder.md` (tutorial/encoder.md#1, score: 0.6970)
- `release-notes.md` (release-notes.md#533, score: 0.6852)

### q18

**Question:** What command runs my app in development mode if I give it a file path?

**Expected source:** `tutorial/first-steps.md`

**Retrieved sources:**

- `tutorial/frontend.md` (tutorial/frontend.md#1, score: 0.4439)
- `tutorial/frontend.md` (tutorial/frontend.md#5, score: 0.4245)
- `tutorial/frontend.md` (tutorial/frontend.md#0, score: 0.4170)
- `tutorial/static-files.md` (tutorial/static-files.md#0, score: 0.4139)
- `tutorial/frontend.md` (tutorial/frontend.md#4, score: 0.3926)

### q20

**Question:** Where are the interactive API docs when running locally?

**Expected source:** `tutorial/first-steps.md`

**Retrieved sources:**

- `index.md` (index.md#12, score: 0.5556)
- `features.md` (features.md#1, score: 0.5469)
- `tutorial/first-steps.md` (tutorial/first-steps.md#8, score: 0.5349)
- `tutorial/first-steps.md` (tutorial/first-steps.md#4, score: 0.5313)
- `tutorial/path-params.md` (tutorial/path-params.md#4, score: 0.5170)

### q29

**Question:** Why should an application avoid storing plaintext passwords?

**Expected source:** `tutorial/security/simple-oauth2.md`

**Retrieved sources:**

- `tutorial/security/simple-oauth2.md` (tutorial/security/simple-oauth2.md#8, score: 0.4543)
- `tutorial/security/oauth2-jwt.md` (tutorial/security/oauth2-jwt.md#4, score: 0.4459)
- `tutorial/extra-models.md` (tutorial/extra-models.md#4, score: 0.3731)
- `tutorial/security/oauth2-jwt.md` (tutorial/security/oauth2-jwt.md#6, score: 0.3641)
- `advanced/security/http-basic-auth.md` (advanced/security/http-basic-auth.md#6, score: 0.3599)

### q31

**Question:** What does FastAPI do with the output data when a response_model is declared?

**Expected source:** `tutorial/response-model.md`

**Retrieved sources:**

- `advanced/response-headers.md` (advanced/response-headers.md#0, score: 0.7113)
- `tutorial/response-model.md` (tutorial/response-model.md#4, score: 0.7044)
- `advanced/response-change-status-code.md` (advanced/response-change-status-code.md#1, score: 0.7038)
- `advanced/additional-status-codes.md` (advanced/additional-status-codes.md#0, score: 0.6979)
- `advanced/custom-response.md` (advanced/custom-response.md#8, score: 0.6888)

### q32

**Question:** How does FastAPI identify a function parameter as a query parameter?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#0, score: 0.7052)
- `tutorial/body.md` (tutorial/body.md#6, score: 0.7047)
- `tutorial/query-params.md` (tutorial/query-params.md#2, score: 0.6984)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#15, score: 0.6490)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#4, score: 0.6336)

### q33

**Question:** What happens when a query parameter has a default value in FastAPI?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#0, score: 0.7016)
- `tutorial/query-params.md` (tutorial/query-params.md#2, score: 0.6989)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#15, score: 0.6534)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#3, score: 0.6196)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#7, score: 0.6098)

### q34

**Question:** What does FastAPI do when a request arrives and a dependency is declared using Depends?

**Expected source:** `tutorial/dependencies/index.md`

**Retrieved sources:**

- `tutorial/dependencies/dependencies-with-yield.md` (tutorial/dependencies/dependencies-with-yield.md#9, score: 0.7088)
- `advanced/advanced-dependencies.md` (advanced/advanced-dependencies.md#5, score: 0.6639)
- `tutorial/dependencies/index.md` (tutorial/dependencies/index.md#3, score: 0.6552)
- `tutorial/dependencies/index.md` (tutorial/dependencies/index.md#4, score: 0.6546)
- `advanced/advanced-dependencies.md` (advanced/advanced-dependencies.md#2, score: 0.6391)

### q36

**Question:** What happens when an invalid boolean value is provided for a boolean query parameter?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#10, score: 0.4972)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#11, score: 0.4767)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#12, score: 0.4560)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#5, score: 0.4339)
- `tutorial/query-params.md` (tutorial/query-params.md#0, score: 0.4187)

### q37

**Question:** How does FastAPI convert a query parameter declared with a Python type annotation?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#2, score: 0.7650)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#1, score: 0.7117)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#7, score: 0.7019)
- `tutorial/path-params-numeric-validations.md` (tutorial/path-params-numeric-validations.md#0, score: 0.6877)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#4, score: 0.6583)

### q39

**Question:** How can you make a query parameter required in FastAPI?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**

- `tutorial/query-params.md` (tutorial/query-params.md#2, score: 0.7939)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#0, score: 0.7741)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#15, score: 0.7511)
- `release-notes.md` (release-notes.md#452, score: 0.6886)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#1, score: 0.6835)

### q40

**Question:** What happens when a path parameter declared as an integer receives a non-integer string?

**Expected source:** `tutorial/path-params.md`

**Retrieved sources:**

- `tutorial/query-params.md` (tutorial/query-params.md#0, score: 0.4013)
- `tutorial/path-params.md` (tutorial/path-params.md#1, score: 0.3990)
- `tutorial/path-params.md` (tutorial/path-params.md#7, score: 0.3970)
- `tutorial/path-params.md` (tutorial/path-params.md#12, score: 0.3894)
- `tutorial/path-params-numeric-validations.md` (tutorial/path-params-numeric-validations.md#1, score: 0.3841)

### q41

**Question:** How can you prevent clients from sending extra query parameters in FastAPI?

**Expected source:** `tutorial/query-param-models.md`

**Retrieved sources:**

- `tutorial/query-params.md` (tutorial/query-params.md#2, score: 0.6716)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#0, score: 0.6681)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#15, score: 0.6436)
- `tutorial/header-param-models.md` (tutorial/header-param-models.md#5, score: 0.6401)
- `tutorial/query-param-models.md` (tutorial/query-param-models.md#0, score: 0.6373)

### q43

**Question:** Can multiple query parameter models be declared in a FastAPI endpoint?

**Expected source:** `tutorial/query-param-models.md`

**Retrieved sources:**

- `tutorial/query-param-models.md` (tutorial/query-param-models.md#0, score: 0.8061)
- `tutorial/query-param-models.md` (tutorial/query-param-models.md#1, score: 0.6904)
- `tutorial/query-param-models.md` (tutorial/query-param-models.md#4, score: 0.6781)
- `tutorial/body.md` (tutorial/body.md#6, score: 0.6712)
- `tutorial/header-param-models.md` (tutorial/header-param-models.md#5, score: 0.6686)

### q49

**Question:** Which Python imports are needed to add additional query parameter validation using Annotated?

**Expected source:** `tutorial/query-params-str-validations.md`

**Retrieved sources:**

- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#8, score: 0.7708)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#7, score: 0.7033)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#6, score: 0.6913)
- `tutorial/path-params-numeric-validations.md` (tutorial/path-params-numeric-validations.md#2, score: 0.6735)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#11, score: 0.6720)

### q52

**Question:** How do you declare a query parameter that accepts multiple values in FastAPI?

**Expected source:** `tutorial/query-params-str-validations.md`

**Retrieved sources:**

- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#15, score: 0.7830)
- `tutorial/query-params.md` (tutorial/query-params.md#2, score: 0.7197)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#0, score: 0.6845)
- `tutorial/query-param-models.md` (tutorial/query-param-models.md#0, score: 0.6660)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#4, score: 0.6443)

### q54

**Question:** How can you mark a query parameter as deprecated in FastAPI?

**Expected source:** `tutorial/query-params-str-validations.md`

**Retrieved sources:**

- `tutorial/query-params.md` (tutorial/query-params.md#2, score: 0.6928)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#0, score: 0.6758)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#4, score: 0.6444)
- `tutorial/query-params-str-validations.md` (tutorial/query-params-str-validations.md#15, score: 0.6311)
- `release-notes.md` (release-notes.md#12, score: 0.6300)

### q55

**Question:** Can FastAPI query parameters contain an explicit null value like JSON request bodies?

**Expected source:** `tutorial/query-params-str-validations.md`

**Retrieved sources:**

- `release-notes.md` (release-notes.md#30, score: 0.7109)
- `tutorial/body.md` (tutorial/body.md#6, score: 0.6488)
- `tutorial/query-params.md` (tutorial/query-params.md#2, score: 0.6416)
- `tutorial/body-multiple-params.md` (tutorial/body-multiple-params.md#3, score: 0.6320)
- `advanced/using-request-directly.md` (advanced/using-request-directly.md#1, score: 0.6303)

## 7. Unanswerable Questions

- **q21:** How do I connect FastAPI to an Elasticsearch cluster?
- **q22:** Is there an official Terraform module for deploying FastAPI?
- **q23:** How do I reset my company VPN password?
- **q24:** How many vacation days do new hires get?
- **q25:** Which cloud region does our production API run in?

These questions are excluded from Recall@K and MRR. Answer-generation abstention is evaluated separately.

## 8. Conclusion

Vector achieved Recall@5 of 60.00% and MRR of 0.4070.
