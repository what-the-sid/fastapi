# Aadyatthe chuvadukal (First Steps)

> Ith FastAPI yude [First Steps](https://fastapi.tiangolo.com/tutorial/first-steps/) enna page
> simple Malayalatthil aakkiyathaanu. Ivide code ezhuthunnath
> [Malpy](https://github.com/what-the-sid/malpy) yilaanu. Install cheythittillenkil aadyam
> [ith nokkuka](../../../../README.md#install).

Ettavum lalithamaaya FastAPI file ingane irikkum:

```
fastapi il ninnu FastAPI konduvaa

app FastAPI() aanu


@app.edukku("/")
orumichu ith thudakkam():
    {"sandesham": "Namaskaaram"} vitto
```

Ith `main.mal` enna file il pakartthuka.

<details>
<summary>Ithe code Python il</summary>

```python
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def thudakkam():
    return {"sandesham": "Namaskaaram"}
```

</details>

Ini server odikkuka:

```bash
fastapi dev main.mal
```

Appol ithupole kaanaam:

```
 ⚡️ Starting FastAPI in development mode

 🐍 Using import string: main:app

 🌐 Server started at http://127.0.0.1:8000
    Documentation at http://127.0.0.1:8000/docs

  Logs:

INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

`Server started at` enna vari nokkuka. Ningalude computer il app odunna URL aanu ath.

> **Kurippu**
>
> - File inte peru (`main.mal`) kodukkaan marakkaruth. `fastapi dev` ennu maathram ezhuthiyaal
>   `.mal` file thaniye kandupidikkilla.
> - `.mal` file maattiyaal server thaniye puthukkilla. `CTRL+C` amartthi nirutthuka, ennitt veendum
>   odikkuka.

### Onnu nokkaam

Browser il [http://127.0.0.1:8000](http://127.0.0.1:8000) thurakkuka.

Ee JSON utharam kaanaam:

```json
{"sandesham": "Namaskaaram"}
```

### Parishodhich nokkaavunna API docs

Ini [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) thurakkuka.

API yude docs thaniye undaayath kaanaam. Ivide ninnu thanne API parishodhich nokkaam. Ith tharunnath
[Swagger UI](https://github.com/swagger-api/swagger-ui) aanu:

![Swagger UI](https://fastapi.tiangolo.com/img/index/index-01-swagger-ui-simple.png)

### Randaamatthe API docs

Ini [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) thurakkuka.

Ithum thaniye undaaya docs aanu, vere roopatthil. Ith tharunnath
[ReDoc](https://github.com/Redocly/redoc) aanu:

![ReDoc](https://fastapi.tiangolo.com/img/index/index-02-redoc-simple.png)

### OpenAPI

**FastAPI** ningalude API muzhuvan vivarikkunna oru "schema" undaakkum. API kal vivarikkaan ellaavarum
upayogikkunna **OpenAPI** enna reethiyilaanu ath.

#### Enthaanu "schema"

Schema ennaal onninte *roopam*, athaayath vivaranam. Ath engane pravartthikkunnu enna code alla, ath
enthaanu ennu parayunnath maathram.

Oru veedinte plan pole: plan veedalla, pakshe veedu engane irikkum ennu plan parayum.

#### API yude schema

API yude schema engane ezhuthanam ennu parayunna niyamamaanu
[OpenAPI](https://github.com/OAI/OpenAPI-Specification).

API yile vilaasangal, ava edukkunna parameters, angane ellaam ithil undaavum.

#### Vivaratthinte schema

Chilappol "schema" ennaal oru vivaratthinte roopam ennaanu artham, udaaharanatthinu oru JSON inte.

Appol JSON il ethokke perukal und, oronninteyum inam enthaanu ennokke ath parayum.

#### OpenAPI yum JSON Schema yum

OpenAPI ningalude API ye vivarikkunnu. API ayakkunnathum vaangunnathumaaya vivaratthinte roopavum athil
und. Ath ezhuthunnath **JSON Schema** enna reethiyilaanu. JSON inte roopam parayaan ellaavarum
upayogikkunnath athaanu.

#### `openapi.json` nokkaam

OpenAPI schema nerittu kaananamenkil, FastAPI ath oru JSON aayi thaniye undaakkunnund. Ivide nokkuka:
[http://127.0.0.1:8000/openapi.json](http://127.0.0.1:8000/openapi.json).

Ath ingane thudangum:

```
{
    "openapi": "3.1.0",
    "info": {
        "title": "FastAPI",
        "version": "0.1.0"
    },
    "paths": {
        "/": {
            "get": {
                "summary": "Thudakkam",

...
```

#### OpenAPI kond enthaanu upayogam

Mukalil kanda randu docs um undaakunnath ee schema yil ninnaanu.

OpenAPI upayogikkunna vere orupaad docs tools um und. Avayil ethum ningalude **FastAPI** app il
eluppam cherkkaam.

API upayogikkunna mattu programs inu (website, mobile app, IoT angane) venda code thaniye undaakkaanum
ith upayogikkaam.

### App evide ennu `pyproject.toml` il parayaam

Ningalude app ethu file il aanu ennu `pyproject.toml` il ezhuthi vekkaam:

```toml
[tool.fastapi]
entrypoint = "main:app"
```

Appol `fastapi` app edukkunnath ingane aayirikkum:

```
main il ninnu app konduvaa
```

Files ingane oru folder inullil aanenkil:

```
.
├── backend
│   ├── main.mal
│   ├── __init__.py
```

`entrypoint` ingane ezhuthuka:

```toml
[tool.fastapi]
entrypoint = "backend.main:app"
```

Athinte artham:

```
backend.main il ninnu app konduvaa
```

Ingane oru `entrypoint` undenkil file inte peru venda, ith maathram mathi:

```bash
fastapi dev
```

### `fastapi dev` inu file o `--entrypoint` o kodukkaam

File inte peru kodutthaal, athile app `fastapi` thaniye kandupidikkum:

```bash
fastapi dev main.mal
```

Allenkil `--entrypoint` kodukkaam:

```bash
fastapi dev --entrypoint main:app
```

Pakshe appol oro thavanayum ith ormich ezhuthanam. Athukond `pyproject.toml` il `entrypoint` ezhuthi
vekkunnathaanu nallath.

## Oro chuvadaayi nokkaam

### Chuvad 1: `FastAPI` konduvaa

```
fastapi il ninnu FastAPI konduvaa
```

`FastAPI` oru Python class (*tharam*) aanu. API kk vendathellaam tharunnath ithaanu.

> **Kooduthal ariyaan**
>
> `FastAPI` class `Starlette` il ninnaanu undaayath. Athukond
> [Starlette](https://starlette.dev/) il ullathellaam `FastAPI` yilum upayogikkaam.

### Chuvad 2: oru `FastAPI` app undaakkuka

```
app FastAPI() aanu
```

Ivide `app` ennath `FastAPI` class il ninnu undaakkiya oru object aanu.

Ningalude API muzhuvan undaakkunnath ee `app` upayogichaanu.

### Chuvad 3: oru *vazhi* undaakkuka

Oru *vazhi* yil (path operation) randu kaaryangal und: **vilaasam**, **joli**.

#### Vilaasam (path)

URL ile aadyatthe `/` muthal avasaanam vareyulla bhaagamaanu vilaasam.

Udaaharanatthinu, ee URL il:

```
https://example.com/items/foo
```

vilaasam ithaanu:

```
/items/foo
```

> **Kurippu**
>
> Vilaasatthine "endpoint" ennum "route" ennum vilikkaarund.

API undaakkumbol, verevere kaaryangal verthirikkunnath pradhaanamaayum vilaasam kondaanu.

#### Joli (operation)

Aa vilaasatthil enthu cheyyanam ennathaanu joli. HTTP yil ithine "method" ennu vilikkum.

Saadhaarana upayogikkunnava:

| HTTP method | Malpy yil | Enthinu |
| --- | --- | --- |
| `POST` | `@app.kodukku()` | puthiya vivaram undaakkaan |
| `GET` | `@app.edukku()` | vivaram vaayikkaan |
| `PUT` | `@app.maattu()` | vivaram maattaan |
| `DELETE` | `@app.kalayu()` | vivaram kalayaan |

Apoorvamaayi upayogikkunnava:

| HTTP method | Malpy yil |
| --- | --- |
| `PATCH` | `@app.thiruthu()` |
| `OPTIONS` | `@app.options()` |
| `HEAD` | `@app.head()` |
| `TRACE` | `@app.trace()` |

Ore vilaasatthil thanne onno athil kooduthalo jolikal aavaam.

#### Vazhi ezhuthuka

```
@app.edukku("/")
```

Ith **FastAPI** yodu parayunnath: thaazheyulla function aanu ee chodyangal nokkendath:

* vilaasam `/`
* joli `get` (*edukku*)

> **`@` enthaanu?**
>
> Python il `@enthenkilum` ennu ezhuthunnathine "decorator" ennu vilikkum.
>
> Ath oru function inte mukalil vekkum, thalayil oru thoppi vekkunnathupole. (Aa peru vannathum
> anganeyaavaam.)
>
> Decorator thaazheyulla function eduth athukond enthenkilum cheyyum. Ivide ath **FastAPI** yodu
> parayunnu: `/` enna **vilaasatthil** `get` enna **joli** vannaal ee function vilikkuka.

> **Kurippu**
>
> Oro joliyum ningalkk ishtamullathupole upayogikkaam. Mukalil paranjath nalla sheelam
> maathramaanu, **FastAPI** ath nirbandhikkunnilla.
>
> Udaaharanatthinu, GraphQL upayogikkumbol saadhaarana ellaam `POST` kond maathramaanu cheyyunnath.

### Chuvad 4: vazhiyude function ezhuthuka

Nammude **vazhi** ippol ingane:

* **vilaasam**: `/`
* **joli**: `get`
* **function**: `@app.edukku("/")` inu thaazheyullath

```
orumichu ith thudakkam():
```

Ith oru Python function aanu.

`/` enna vilaasatthil `GET` chodyam varumbozhellaam **FastAPI** ith vilikkum.

Ivide ith `orumichu` (`async`) function aanu. `orumichu` illaathe saadhaarana function aayum ezhuthaam:

```
@app.edukku("/")
ith thudakkam():
    {"sandesham": "Namaskaaram"} vitto
```

> **Kurippu**
>
> Ithinte vyathyaasam ariyillenkil, FastAPI yude
> [Async: "In a hurry?"](https://fastapi.tiangolo.com/async/#in-a-hurry) nokkuka (English il).
> Thudakkatthil `orumichu` illaathe ezhuthiyaalum mathi.

### Chuvad 5: utharam thirich kodukkuka

```
    {"sandesham": "Namaskaaram"} vitto
```

`dict`, `list`, allenkil orotta vaakko (`str`) samkhyayo (`int`) thirich kodukkaam.

Pydantic maathrukakalum thirich kodukkaam. Athinte oru udaaharanam
[pookkada example](../../../../examples/main.mal) il und.

Vere palatharam objects um FastAPI thaniye JSON aakkum. Ningal sthiramaayi upayogikkunnath onnu
parishodhich nokku, mikkavaarum ath nadakkum.

### Chuvad 6: ellaavarkkum kittaan server il idaam

Ithuvare app ningalude computer il maathramaanu. Ath internet il ittaal mattullavarkkum upayogikkaam.
Ithine "deploy" ennu parayum.

FastAPI undaakkiya aalum teamum thanne undaakkiyathaanu
**[FastAPI Cloud](https://fastapicloud.com)**. `fastapi deploy` enna orotta command kond app avide idaam.
FastAPI yude open source projects inu pradhaanamaayi panam nalkunnathum avaraanu.

FastAPI open source aanu, ellaavarum upayogikkunna reethikalaanu athil. Athukond vere ethu cloud ilum
ningalkk app idaam. Aa company yude guide nokkuka.

> **Kurippu**
>
> `.mal` file ulla app deploy cheyyunnath njangal parishodhichittilla. Deploy cheyyunnidatth ee FastAPI
> yum Malpy yum install cheyyanam. Sherikkulla projects inu
> [original FastAPI](https://github.com/fastapi/fastapi) upayogikkunnathaanu nallath.

## Churukkam

* `FastAPI` konduvaa.
* Oru `app` undaakkuka.
* `@app.edukku("/")` pole oru **vazhi** ezhuthuka.
* Athinu thaazhe **function** ezhuthuka, udaaharanam: `ith thudakkam():`.
* `fastapi dev main.mal` kond server odikkuka.

Ini vere oru vilaasam cherthu nokku, udaaharanatthinu `@app.edukku("/peru")`. Server nirutthi veendum
odikkaan marakkaruth.

**Aduttath**: [Vilaasatthile parameters](path-params.md)
