# Vilaasatthile parameters (Path Parameters)

> Ith FastAPI yude [Path Parameters](https://fastapi.tiangolo.com/tutorial/path-params/) enna page
> simple Malayalatthil aakkiyathaanu. Aadyam [Aadyatthe chuvadukal](first-steps.md) vaayikkuka.

URL inte oru bhaagam oro thavanayum maaraam. Udaaharanam: `/pookkal/thumba`, `/pookkal/chethi`.
Angane maarunna bhaagam `{ }` inullil ezhuthuka:

```
fastapi il ninnu FastAPI konduvaa

app FastAPI() aanu


@app.edukku("/pookkal/{poovu_id}")
orumichu ith poovu_nokku(poovu_id):
    {"poovu_id": poovu_id} vitto
```

URL il `{poovu_id}` inte sthaanatthu varunnath, function inu `poovu_id` aayi kittum. Randidatthum peru
onnu thanne aavanam.

Ith `main.mal` il ezhuthi `fastapi dev main.mal` odikkuka. Ennitt
[http://127.0.0.1:8000/pookkal/thumba](http://127.0.0.1:8000/pookkal/thumba) thurannaal ith kaanaam:

```json
{"poovu_id":"thumba"}
```

> **Orkkuka**: ee page ile oro udaaharanavum parishodhikkaan, `main.mal` maattiya shesham server
> nirutthi (`CTRL+C`) veendum odikkuka.

## Inam parayaam

Parameter vaakkaano samkhyayaano ennu parayaam. Athinu perinu shesham `:` ittu inam ezhuthuka:

```
@app.edukku("/pookkal/{poovu_id}")
orumichu ith poovu_nokku(poovu_id: akkam):
    {"poovu_id": poovu_id} vitto
```

Ivide `poovu_id` oru `akkam` aanu, athaayath poorna samkhya (`int`).

Saadhaarana upayogikkunna inangal:

| Malpy | Python | Enthaanu |
| --- | --- | --- |
| `vaakku` | `str` | vaakku, udaaharanam `"thumba"` |
| `akkam` | `int` | poorna samkhya, udaaharanam `3` |
| `dasamsham` | `float` | dasamsham ulla samkhya, udaaharanam `4.2` |
| `bool` | `bool` | `sheri` athava `thettu` |

## Vivaram thaniye maattum

Ini [http://127.0.0.1:8000/pookkal/3](http://127.0.0.1:8000/pookkal/3) thurannaal:

```json
{"poovu_id":3}
```

> **Shraddhikkuka**
>
> Utharatthil `3` aanu, `"3"` alla. URL il ellaam vaakkukalaanu. Pakshe `akkam` ennu
> paranjathukond **FastAPI** athine thaniye samkhyayaakki.

## Vivaram thaniye parishodhikkum

Samkhyaykk pakaram vaakku kodutthaalo? Udaaharanam:
[http://127.0.0.1:8000/pookkal/thumba](http://127.0.0.1:8000/pookkal/thumba). Appol ee pizha kaanaam:

```json
{
  "detail": [
    {
      "type": "int_parsing",
      "loc": [
        "path",
        "poovu_id"
      ],
      "msg": "Input should be a valid integer, unable to parse string as an integer",
      "input": "thumba"
    }
  ]
}
```

`thumba` oru samkhyayallallo, athukondaanu.
[http://127.0.0.1:8000/pookkal/4.2](http://127.0.0.1:8000/pookkal/4.2) thurannaalum ithe pizha varum,
kaaranam `4.2` poorna samkhyayalla.

Pizha vaayikkunnath ingane:

* `loc`: pizha evide. Ivide vilaasatthile (`path`) `poovu_id` il.
* `msg`: enthaanu pizha. Ivide: poorna samkhya venam, ee vaakku samkhyayaakkaan pattilla.
* `input`: kittiya vila.

Ithinu vendi ningal oru code um ezhuthiyilla. `akkam` ennu paranjath maathram mathi.

## Docs

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) thurannaal, API yude docs thaniye undaayath
kaanaam. Parameter poorna samkhya (`integer`) aanennu avide kaanikkum.

Ith FastAPI yude original page ile chithramaanu, athukond perukal vyathyaasam und:

![Swagger UI](https://fastapi.tiangolo.com/img/tutorial/path-params/image01.png)

[http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) ilum docs und:

![ReDoc](https://fastapi.tiangolo.com/img/tutorial/path-params/image02.png)

Ith undaakkunnath
[OpenAPI](https://github.com/OAI/OpenAPI-Specification/blob/main/versions/3.1.0.md) enna pothu
reethiyilaanu. Athukond vere pala tools um ithinodu cherum, pala bhaashakalil code thaniye
undaakkunnava ulppede.

## Pydantic

Parishodhana muzhuvan pinnil cheyyunnath [Pydantic](https://pydantic.dev/docs/) enna library aanu.
Mukalil paranja inangal koodaathe, kooduthal valiya inangalum athinu ariyaam.

## Kramam pradhaanamaanu

Randu vazhikal undennu vicharikkuka:

* `/aalukal/njaan`: ippozhatthe aalude vivaram
* `/aalukal/{aal_id}`: ethenkilum oraalude vivaram

FastAPI vazhikal mukalil ninnu thaazhekk nokkum. Athukond maaraattha vilaasam **aadyam** ezhuthanam:

```
@app.edukku("/aalukal/njaan")
orumichu ith ente_vivaram():
    {"aal_id": "ippozhatthe aal"} vitto


@app.edukku("/aalukal/{aal_id}")
orumichu ith aale_nokku(aal_id: vaakku):
    {"aal_id": aal_id} vitto
```

Thirich ezhuthiyaal, `/aalukal/njaan` thurakkumbol `{aal_id}` ulla vazhi aadyam cherum. "njaan" enna
peru ulla aal aanennu FastAPI karuthum.

Athupole, ore vazhi randu thavana ezhuthiyittu kaaryamilla:

```
@app.edukku("/pookkal")
orumichu ith pookkal_nokku():
    ["thumba", "chethi"] vitto


@app.edukku("/pookkal")
orumichu ith pookkal_nokku2():
    ["rosa", "mulla"] vitto
```

Ivide eppozhum aadyatthethaanu odunnath.

## Chila vilakal maathram anuvadikkaam

Ethu vilayum pattilla, chilath maathram mathi ennundenkil Python inte `Enum` upayogikkaam.

### Oru `Enum` undaakkuka

`StrEnum` konduvaa, athil ninnu oru class (*tharam*) undaakkuka. Anuvadikkunna vilakal athil ezhuthuka:

```
enum il ninnu StrEnum konduvaa

fastapi il ninnu FastAPI konduvaa


tharam Poovu(StrEnum):
    thumba "thumba" aanu
    chethi "chethi" aanu
    jamanthi "jamanthi" aanu


app FastAPI() aanu


@app.edukku("/pookkal/{poovu}")
orumichu ith poovu_nokku(poovu: Poovu):
    poovu == Poovu.thumba aanengil:
        {"poovu": poovu, "niram": "vella"} vitto
    poovu.value == "chethi" aanengil:
        {"poovu": poovu, "niram": "chuvappu"} vitto
    {"poovu": poovu, "niram": "manja"} vitto
```

`StrEnum` ile vilakal vaakkukal thanneyaanu, docs ilum ava angane thanne kaanikkum.

### Parameter inte inamaayi kodukkuka

`poovu: Poovu` ennu ezhuthiyappol, `Poovu` il ulla moonnu vilakal maathrame anuvadikku. `/pookkal/rosa`
thurannaal pizha varum.

### Docs il nokkaam

Anuvadicha vilakal nerathe ariyaavunnathukond, docs il ava oru pattikayaayi kaanikkum. Ivideyum chithram
original page ilethaanu:

![Enum](https://fastapi.tiangolo.com/img/tutorial/path-params/image03.png)

### `Enum` vila upayogikkaam

* **Thaaratthamyam cheyyaan**: `poovu == Poovu.thumba` ennu nokkaam.
* **Ullile vaakku edukkaan**: `poovu.value`. Ivide athu `"chethi"` polulla vaakku tharum.
* **Thirich kodukkaan**: `poovu` nerittu utharatthil vekkaam. FastAPI athine vaakkaakki ayakkum.

`/pookkal/thumba` thurannaal client inu kittunnath:

```json
{"poovu":"thumba","niram":"vella"}
```

## Vilaasatthinullil vere oru vilaasam

Chilappol parameter il thanne `/` undaavaam. Udaaharanam: `veedu/anu/kurippu.txt` enna file inte sthaanam.

Appol perinu shesham `:path` cherkkuka:

```
@app.edukku("/files/{file_vazhi:path}")
orumichu ith file_nokku(file_vazhi: vaakku):
    {"file_vazhi": file_vazhi} vitto
```

`/files/veedu/anu/kurippu.txt` thurannaal:

```json
{"file_vazhi":"veedu/anu/kurippu.txt"}
```

> **Kurippu**
>
> - Vila `/` il thudanganamenkil URL il randu `/` venam: `/files//veedu/anu/kurippu.txt`.
> - Ith Starlette il ninnulla soukaryamaanu. OpenAPI yil ithinu vazhiyilla, athukond parameter il
>   `/` varaamennu docs il kaanikkilla. Ennaalum docs pravartthikkum.

## Churukkam

Parameter inte inam orikkal ezhuthiyaal **FastAPI** ithellaam thaniye cheyyum:

* URL ile vaakku sheriyaaya inamaakkum.
* Vila sheriyaano ennu parishodhikkum, allenkil vyakthamaaya pizha ayakkum.
* Docs undaakkum.

Python il ezhuthumbol editor sahaayavum kittum. `.mal` files inu athu ippol illa.

**Aduttath**: [Thirachil parameters](query-params.md)
