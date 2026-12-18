# RAG Retrieval Evaluation Report

**Generated:** 2026-12-17T23:47:12+05:30

## 1. Evaluation Overview

This report evaluates the retrieval component of the FastAPI Docs Q&A Assistant.

The evaluation checks whether the system retrieves the documentation chunks containing the expected evidence for each answerable question.

### Dataset Summary

| Metric | Value |
|---|---:|
| Total questions | 40 |
| Answerable questions | 35 |
| Unanswerable questions | 5 |
| Retrieval top K | 5 |

## 2. Evaluation Methodology

### Answerable questions

An answerable question is one for which the required information exists in the FastAPI documentation corpus.

For each answerable question, the retrieval system searches for the top 5 chunks.

A retrieved chunk is considered relevant only when its source file matches the expected source file and its text contains the expected evidence.

### Unanswerable questions

An unanswerable question is one for which the required information is not available in the documentation corpus.

These questions are counted in the dataset summary but are excluded from Recall@K and MRR calculations.

## 3. Evaluation Metrics

### Recall@K

Recall@K measures how many answerable questions have at least one relevant chunk within the top K retrieved results.

**Formula:** Successful retrievals / Total answerable questions

**Result:** 21 / 35 = 0.6000 (60.00%)

### Mean Reciprocal Rank (MRR)

MRR measures how highly the first relevant chunk appears in the retrieved results.

A relevant chunk at rank 1 receives 1.0, rank 2 receives 0.5, rank 3 receives approximately 0.333, and a question with no relevant chunk receives 0.

**Formula:** Average of the reciprocal rank of the first relevant result for every answerable question.

**Result:** 0.3862

## 4. Overall Results

| Metric | Result |
|---|---:|
| Recall@5 | 60.00% |
| MRR | 0.3862 |
| Successful retrievals | 21/35 |
| Failed retrievals | 14 |

## 5. Per-Question Retrieval Results

The following sections show the retrieved chunks for each answerable question and whether the expected evidence was found.

### q01

**Question:** How do I return an HTTP error such as 404 to the client?

**Expected answer:** Raise an HTTPException.

**Expected source:** `tutorial/handling-errors.md`

**Expected evidence:** To return HTTP responses with errors to the client you use `HTTPException`.

**Relevant chunk rank:** 4

**Reciprocal rank:** 0.2500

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

**Relevant chunk rank:** 1

**Reciprocal rank:** 1.0000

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

**Relevant chunk rank:** 1

**Reciprocal rank:** 1.0000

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

**Relevant chunk rank:** 2

**Reciprocal rank:** 0.5000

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

**Relevant chunk rank:** 3

**Reciprocal rank:** 0.3333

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

**Relevant chunk rank:** 3

**Reciprocal rank:** 0.3333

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

**Relevant chunk rank:** 2

**Reciprocal rank:** 0.5000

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

**Relevant chunk rank:** 2

**Reciprocal rank:** 0.5000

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

**Relevant chunk rank:** 1

**Reciprocal rank:** 1.0000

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

No relevant chunk was found in the retrieved results.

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

No relevant chunk was found in the retrieved results.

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

No relevant chunk was found in the retrieved results.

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

**Relevant chunk rank:** 1

**Reciprocal rank:** 1.0000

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

**Relevant chunk rank:** 5

**Reciprocal rank:** 0.2000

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

**Relevant chunk rank:** 5

**Reciprocal rank:** 0.2000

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

**Relevant chunk rank:** 2

**Reciprocal rank:** 0.5000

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

**Relevant chunk rank:** 1

**Reciprocal rank:** 1.0000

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

No relevant chunk was found in the retrieved results.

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

**Relevant chunk rank:** 5

**Reciprocal rank:** 0.2000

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

No relevant chunk was found in the retrieved results.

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

**Relevant chunk rank:** 1

**Reciprocal rank:** 1.0000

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

**Relevant chunk rank:** 1

**Reciprocal rank:** 1.0000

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

**Relevant chunk rank:** 1

**Reciprocal rank:** 1.0000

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

No relevant chunk was found in the retrieved results.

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

**Relevant chunk rank:** 2

**Reciprocal rank:** 0.5000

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

No relevant chunk was found in the retrieved results.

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

No relevant chunk was found in the retrieved results.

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

No relevant chunk was found in the retrieved results.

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

No relevant chunk was found in the retrieved results.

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

**Relevant chunk rank:** 2

**Reciprocal rank:** 0.5000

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

No relevant chunk was found in the retrieved results.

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

No relevant chunk was found in the retrieved results.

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

**Relevant chunk rank:** 1

**Reciprocal rank:** 1.0000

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

No relevant chunk was found in the retrieved results.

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

No relevant chunk was found in the retrieved results.

| Rank | Chunk ID | Source | Score | Relevant |
|---:|---|---|---:|---|
| 1 | `tutorial/query-params.md#0` | `tutorial/query-params.md` | 0.4013 | No |
| 2 | `tutorial/path-params.md#1` | `tutorial/path-params.md` | 0.3990 | No |
| 3 | `tutorial/path-params.md#7` | `tutorial/path-params.md` | 0.3970 | No |
| 4 | `tutorial/path-params.md#12` | `tutorial/path-params.md` | 0.3894 | No |
| 5 | `tutorial/path-params-numeric-validations.md#1` | `tutorial/path-params-numeric-validations.md` | 0.3841 | No |

## 6. Retrieval Failure Analysis

There were 14 answerable questions for which no relevant chunk was found in the top 5 results.

### q10

**Question:** Where can I see the raw OpenAPI schema my app generates?

**Expected source:** `tutorial/first-steps.md`

**Retrieved sources:**
- `tutorial/first-steps.md` (chunk: `tutorial/first-steps.md#5`, score: 0.7664)
- `tutorial/first-steps.md` (chunk: `tutorial/first-steps.md#6`, score: 0.6991)
- `how-to/general.md` (chunk: `how-to/general.md#4`, score: 0.6872)
- `how-to/extending-openapi.md` (chunk: `how-to/extending-openapi.md#1`, score: 0.6868)
- `advanced/path-operation-advanced-configuration.md` (chunk: `advanced/path-operation-advanced-configuration.md#4`, score: 0.6660)

### q11

**Question:** What is the URL of the alternative documentation page?

**Expected source:** `tutorial/first-steps.md`

**Retrieved sources:**
- `tutorial/metadata.md` (chunk: `tutorial/metadata.md#8`, score: 0.4674)
- `index.md` (chunk: `index.md#12`, score: 0.4130)
- `tutorial/path-params.md` (chunk: `tutorial/path-params.md#4`, score: 0.4115)
- `how-to/general.md` (chunk: `how-to/general.md#5`, score: 0.4031)
- `alternatives.md` (chunk: `alternatives.md#2`, score: 0.4006)

### q12

**Question:** How do I convert a Pydantic model into JSON-compatible data, for example to store it in a database?

**Expected source:** `tutorial/encoder.md`

**Retrieved sources:**
- `advanced/json-base64-bytes.md` (chunk: `advanced/json-base64-bytes.md#2`, score: 0.7169)
- `tutorial/first-steps.md` (chunk: `tutorial/first-steps.md#18`, score: 0.7109)
- `tutorial/schema-extra-example.md` (chunk: `tutorial/schema-extra-example.md#1`, score: 0.7092)
- `tutorial/encoder.md` (chunk: `tutorial/encoder.md#1`, score: 0.6970)
- `release-notes.md` (chunk: `release-notes.md#533`, score: 0.6852)

### q18

**Question:** What command runs my app in development mode if I give it a file path?

**Expected source:** `tutorial/first-steps.md`

**Retrieved sources:**
- `tutorial/frontend.md` (chunk: `tutorial/frontend.md#1`, score: 0.4439)
- `tutorial/frontend.md` (chunk: `tutorial/frontend.md#5`, score: 0.4245)
- `tutorial/frontend.md` (chunk: `tutorial/frontend.md#0`, score: 0.4170)
- `tutorial/static-files.md` (chunk: `tutorial/static-files.md#0`, score: 0.4139)
- `tutorial/frontend.md` (chunk: `tutorial/frontend.md#4`, score: 0.3926)

### q20

**Question:** Where are the interactive API docs when running locally?

**Expected source:** `tutorial/first-steps.md`

**Retrieved sources:**
- `index.md` (chunk: `index.md#12`, score: 0.5556)
- `features.md` (chunk: `features.md#1`, score: 0.5469)
- `tutorial/first-steps.md` (chunk: `tutorial/first-steps.md#8`, score: 0.5349)
- `tutorial/first-steps.md` (chunk: `tutorial/first-steps.md#4`, score: 0.5313)
- `tutorial/path-params.md` (chunk: `tutorial/path-params.md#4`, score: 0.5170)

### q29

**Question:** Why should an application avoid storing plaintext passwords?

**Expected source:** `tutorial/security/simple-oauth2.md`

**Retrieved sources:**
- `tutorial/security/simple-oauth2.md` (chunk: `tutorial/security/simple-oauth2.md#8`, score: 0.4543)
- `tutorial/security/oauth2-jwt.md` (chunk: `tutorial/security/oauth2-jwt.md#4`, score: 0.4459)
- `tutorial/extra-models.md` (chunk: `tutorial/extra-models.md#4`, score: 0.3731)
- `tutorial/security/oauth2-jwt.md` (chunk: `tutorial/security/oauth2-jwt.md#6`, score: 0.3641)
- `advanced/security/http-basic-auth.md` (chunk: `advanced/security/http-basic-auth.md#6`, score: 0.3599)

### q31

**Question:** What does FastAPI do with the output data when a response_model is declared?

**Expected source:** `tutorial/response-model.md`

**Retrieved sources:**
- `advanced/response-headers.md` (chunk: `advanced/response-headers.md#0`, score: 0.7113)
- `tutorial/response-model.md` (chunk: `tutorial/response-model.md#4`, score: 0.7044)
- `advanced/response-change-status-code.md` (chunk: `advanced/response-change-status-code.md#1`, score: 0.7038)
- `advanced/additional-status-codes.md` (chunk: `advanced/additional-status-codes.md#0`, score: 0.6979)
- `advanced/custom-response.md` (chunk: `advanced/custom-response.md#8`, score: 0.6888)

### q32

**Question:** How does FastAPI identify a function parameter as a query parameter?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#0`, score: 0.7052)
- `tutorial/body.md` (chunk: `tutorial/body.md#6`, score: 0.7047)
- `tutorial/query-params.md` (chunk: `tutorial/query-params.md#2`, score: 0.6984)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#15`, score: 0.6490)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#4`, score: 0.6336)

### q33

**Question:** What happens when a query parameter has a default value in FastAPI?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#0`, score: 0.7016)
- `tutorial/query-params.md` (chunk: `tutorial/query-params.md#2`, score: 0.6989)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#15`, score: 0.6534)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#3`, score: 0.6196)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#7`, score: 0.6098)

### q34

**Question:** What does FastAPI do when a request arrives and a dependency is declared using Depends?

**Expected source:** `tutorial/dependencies/index.md`

**Retrieved sources:**
- `tutorial/dependencies/dependencies-with-yield.md` (chunk: `tutorial/dependencies/dependencies-with-yield.md#9`, score: 0.7088)
- `advanced/advanced-dependencies.md` (chunk: `advanced/advanced-dependencies.md#5`, score: 0.6639)
- `tutorial/dependencies/index.md` (chunk: `tutorial/dependencies/index.md#3`, score: 0.6552)
- `tutorial/dependencies/index.md` (chunk: `tutorial/dependencies/index.md#4`, score: 0.6546)
- `advanced/advanced-dependencies.md` (chunk: `advanced/advanced-dependencies.md#2`, score: 0.6391)

### q36

**Question:** What happens when an invalid boolean value is provided for a boolean query parameter?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#10`, score: 0.4972)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#11`, score: 0.4767)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#12`, score: 0.4560)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#5`, score: 0.4339)
- `tutorial/query-params.md` (chunk: `tutorial/query-params.md#0`, score: 0.4187)

### q37

**Question:** How does FastAPI convert a query parameter declared with a Python type annotation?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#2`, score: 0.7650)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#1`, score: 0.7117)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#7`, score: 0.7019)
- `tutorial/path-params-numeric-validations.md` (chunk: `tutorial/path-params-numeric-validations.md#0`, score: 0.6877)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#4`, score: 0.6583)

### q39

**Question:** How can you make a query parameter required in FastAPI?

**Expected source:** `tutorial/query-params.md`

**Retrieved sources:**
- `tutorial/query-params.md` (chunk: `tutorial/query-params.md#2`, score: 0.7939)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#0`, score: 0.7741)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#15`, score: 0.7511)
- `release-notes.md` (chunk: `release-notes.md#452`, score: 0.6886)
- `tutorial/query-params-str-validations.md` (chunk: `tutorial/query-params-str-validations.md#1`, score: 0.6835)

### q40

**Question:** What happens when a path parameter declared as an integer receives a non-integer string?

**Expected source:** `tutorial/path-params.md`

**Retrieved sources:**
- `tutorial/query-params.md` (chunk: `tutorial/query-params.md#0`, score: 0.4013)
- `tutorial/path-params.md` (chunk: `tutorial/path-params.md#1`, score: 0.3990)
- `tutorial/path-params.md` (chunk: `tutorial/path-params.md#7`, score: 0.3970)
- `tutorial/path-params.md` (chunk: `tutorial/path-params.md#12`, score: 0.3894)
- `tutorial/path-params-numeric-validations.md` (chunk: `tutorial/path-params-numeric-validations.md#1`, score: 0.3841)

## 7. Unanswerable Questions

The following questions are marked unanswerable in the evaluation dataset. They are excluded from retrieval Recall@K and MRR.

- **q21:** How do I connect FastAPI to an Elasticsearch cluster?
- **q22:** Is there an official Terraform module for deploying FastAPI?
- **q23:** How do I reset my company VPN password?
- **q24:** How many vacation days do new hires get?
- **q25:** Which cloud region does our production API run in?

Note: This report does not calculate answer-generation abstention rate. That is outside the current Floor A scope.

## 8. Conclusion

The current retrieval baseline achieved Recall@5 of 60.00% and MRR of 0.3862.

The system successfully retrieved relevant evidence for 21 out of 35 answerable questions.

These results are the baseline measurements for the current RAG retrieval implementation. Future improvements can be evaluated against these measurements.
