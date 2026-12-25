# FastAPI in Malpy

[FastAPI](https://github.com/fastapi/fastapi), the Python web framework, with its library code
written in **[Malpy](https://github.com/what-the-sid/malpy)**: Python in Malayalam.

Both Python's words and FastAPI's own names are in simple Malayalam. It is the same framework:
Python programs use it exactly as before, and you can also write your own API in Malayalam. This is FastAPI's own code for running a background task:

<table>
<tr><th>Malpy</th><th>Python</th></tr>
<tr>
<td>

```
orumichu ith __call__(ente) -> onnumilla:
    ente.panikal ile oro pani:
        koode _joli(peru="background_task", pravruthi=pani.func):
            kaathirikku pani()
```

</td>
<td>

```python
async def __call__(self) -> None:
    for task in self.tasks:
        with _operation(name="background_task", function=task.func):
            await task()
```

</td>
</tr>
</table>

This is an unofficial fork, made for learning and for fun. For real projects, use the
[original FastAPI](https://github.com/fastapi/fastapi).

## Install

You need Python 3.11 or newer.

```bash
pip install "fastapi[standard] @ git+https://github.com/what-the-sid/fastapi"
```

This also installs Malpy. It replaces any FastAPI you already have in that environment, so use a new
[virtual environment](https://docs.python.org/3/library/venv.html).

## Write an API in Malayalam

New to FastAPI? These pages teach it in simple Malayalam:

1. [First Steps](docs/ml/docs/tutorial/first-steps.md)
2. [Path Parameters](docs/ml/docs/tutorial/path-params.md)
3. [Query Parameters](docs/ml/docs/tutorial/query-params.md)
4. [Request Body](docs/ml/docs/tutorial/body.md)

Save this as `main.mal`. It is a small flower shop, and it is also in
[`examples/main.mal`](examples/main.mal).

```
fastapi il ninnu FastAPI, HTTPKuzhappam konduvaa
pydantic il ninnu Maathruka konduvaa

app FastAPI(thalakkuri="Pookkada") aanu

pookkal {"thumba": 10, "chethi": 20, "jamanthi": 35} aanu


tharam Order(Maathruka):
    poovu: vaakku
    ennam: akkam


@app.edukku("/pookkal")
ith ellaa_pookkal():
    pookkal vitto


@app.kodukku("/order")
orumichu ith order_cheyyu(order: Order):
    pookkal il order.poovu illengil:
        eriyu HTTPKuzhappam(avastha_code=404, vivaram="Aa poovu ivide illa")
    {"poovu": order.poovu, "vila": pookkal[order.poovu] * order.ennam} vitto
```

Run it:

```bash
fastapi run main.mal
```

- <http://127.0.0.1:8000/pookkal> shows the flowers and their prices.
- <http://127.0.0.1:8000/docs> is a page where you can try every part of the API, including `/order`.

FastAPI checks the data for you: an order with `"ennam": "moonnu"` is refused, because `ennam` must
be a whole number.

`fastapi dev main.mal` works too, but it only restarts by itself when a `.py` file changes. After
editing a `.mal` file, stop it and start it again.

## Words you will see

| Malpy | Python |
| --- | --- |
| `fastapi il ninnu FastAPI konduvaa` | `from fastapi import FastAPI` |
| `app FastAPI() aanu` | `app = FastAPI()` |
| `@app.edukku("/")`, `@app.kodukku("/")` | `@app.get("/")`, `@app.post("/")` |
| `maattu`, `thiruthu`, `kalayu` | `put`, `patch`, `delete` |
| `tharam Order(Maathruka):` | `class Order(BaseModel):` |
| `poovu: vaakku`, `ennam: akkam` | `poovu: str`, `ennam: int` |
| `Chodyam`, `Utharam` | `Request`, `Response` |
| `Vilaasam`, `Thirachil`, `Kaaryam`, `Thalakkettu` | `Path`, `Query`, `Body`, `Header` |
| `Venam(f)` | `Depends(f)` |
| `ith vila():` | `def vila():` |
| `orumichu ith vila():` | `async def vila():` |
| `x kaathirikku f() aanu` | `x = await f()` |
| `x vitto` | `return x` |
| `eriyu HTTPKuzhappam(avastha_code=404)` | `raise HTTPException(status_code=404)` |
| `x aanengil:`, `allengil:` | `if x:`, `else:` |
| `items ile oro item:` | `for item in items:` |
| `koode f() aayi x:` | `with f() as x:` |

The [Malpy README](https://github.com/what-the-sid/malpy#language-reference) has the full list, and
you can try the language [in your browser](https://what-the-sid.github.io/malpy/).

These words always mean FastAPI's names, so don't use them for your own data: a field called
`vivaram` would reach your users as `detail`. The English names still work too.

Everything else is as in FastAPI, so its [documentation](https://fastapi.tiangolo.com) applies here too.

## How it works

- The library is the `.mal` files in [`fastapi/`](fastapi). They were made from FastAPI
  0.168.4 with Malpy's own translator, not by hand.
- Python's words and most names are in Malayalam. The words used for names are listed in
  [`fastapi/malpy_words.txt`](fastapi/malpy_words.txt). Python still sees the English names, so other
  programs keep working.
- The comments and explanations inside the library are in simple Malayalam too. Python's `help()`
  shows them. The code examples in them are ordinary Python.
- Still in English: rare technical words, file names, error and warning messages (other programs
  check for them), and the documentation in [`docs/`](docs), apart from
  the [four pages above](#write-an-api-in-malayalam).
- Two short Python files remain: `__init__.py`, which lets Python load the `.mal` files, and
  `__main__.py`, which lets `python -m fastapi` start.
- Malpy turns each file into Python when it is first imported. Python saves the result, so later
  starts are faster.
- Error messages show the `.mal` file and the right line.
- Editors and type checkers cannot read `.mal` files, so they show no suggestions for this version.

To see any file as Python:

```bash
malpy to_py fastapi/routing.mal
```

## Tests

FastAPI's own tests are still in Python and check the Malpy version. With
[uv](https://docs.astral.sh/uv/) installed:

```bash
uv run --no-default-groups --group tests --all-extras pytest tests -n auto --dist loadgroup
```

## Credits and license

FastAPI is made by [Sebastián Ramírez](https://github.com/tiangolo) and its
[contributors](https://github.com/fastapi/fastapi/graphs/contributors). They are not involved in
this fork. It is under the same [MIT license](LICENSE).
