# Thirachil parameters (Query Parameters)

> Ith FastAPI yude [Query Parameters](https://fastapi.tiangolo.com/tutorial/query-params/) enna page
> simple Malayalatthil aakkiyathaanu. Aadyam [Vilaasatthile parameters](path-params.md) vaayikkuka.

Function il ezhuthiya oru parameter vilaasatthil (`{ }` inullil) illenkil, FastAPI athine **thirachil**
(query) parameter aayi edukkum:

```
fastapi il ninnu FastAPI konduvaa

app FastAPI() aanu


pookkal ["thumba", "chethi", "jamanthi", "mulla", "rosa"] aanu


@app.edukku("/pookkal/")
orumichu ith pookkal_nokku(vidu: akkam = 0, ethra: akkam = 3):
    pookkal[vidu : vidu + ethra] vitto
```

URL il `?` inu shesham varunnathaanu thirachil. `peru=vila` ennu ezhuthum, onnil kooduthal undenkil
idayil `&` idum.

Udaaharanatthinu, ee URL il:

```
http://127.0.0.1:8000/pookkal/?vidu=0&ethra=3
```

randu thirachil parameters und:

* `vidu`: vila `0` (thudakkatthil ethra poovu vidanam)
* `ethra`: vila `3` (ethra poovu venam)

URL il ellaam vaakkukalaanu. Pakshe ivide `akkam` ennu paranjathukond FastAPI ava samkhyayaakkum,
sheriyaano ennu parishodhikkum, docs ilum cherkkum. Vilaasatthile parameters pole thanne.

## Pathivu vila

Thirachil parameters URL il eppozhum venamennilla. Athukond avaykk pathivu vila (default) kodukkaam.
Mukalile code il `vidu: akkam = 0`, `ethra: akkam = 3` ennathil `0` um `3` um aanu pathivu vilakal.

Athukond ith thurannaal:

```
http://127.0.0.1:8000/pookkal/
```

ithu thuranna athe phalam kittum:

```
http://127.0.0.1:8000/pookkal/?vidu=0&ethra=3
```

```json
["thumba","chethi","jamanthi"]
```

Ini ith thurannaal:

```
http://127.0.0.1:8000/pookkal/?vidu=2
```

* `vidu` `2` aakum, kaaranam URL il angane paranju.
* `ethra` `3` thanne, kaaranam athaanu pathivu vila.

```json
["jamanthi","mulla","rosa"]
```

## Venamenkil maathram kodukkaavunna parameters

Pathivu vila `onnumilla` (`None`) aakkiyaal, aa parameter kodukkaatheyum irikkaam:

```
@app.edukku("/pookkal/{poovu_id}")
orumichu ith poovu_nokku(poovu_id: vaakku, niram: vaakku | onnumilla = onnumilla):
    niram aanengil:
        {"poovu_id": poovu_id, "niram": niram} vitto
    {"poovu_id": poovu_id} vitto
```

`vaakku | onnumilla` ennaal "vaakku athava onnumilla" ennaanu artham.

| URL | Utharam |
| --- | --- |
| `/pookkal/thumba` | `{"poovu_id":"thumba"}` |
| `/pookkal/thumba?niram=vella` | `{"poovu_id":"thumba","niram":"vella"}` |

> **Shraddhikkuka**
>
> `poovu_id` vilaasatthil und, `niram` illa. Athu nokki FastAPI thaniye manassilaakkum: `poovu_id`
> vilaasatthile parameter, `niram` thirachil parameter.

## `sheri` yum `thettu` um

`bool` inavum upayogikkaam. Athinte vila `sheri` (`True`) athava `thettu` (`False`) aanu:

```
@app.edukku("/pookkal/{poovu_id}")
orumichu ith poovu_nokku(poovu_id: vaakku, churukki: bool = thettu):
    phalam {"poovu_id": poovu_id} aanu
    churukki allengil:
        phalam["kurippu"] "Ithu nalla bhangiyulla poovaanu" aanu
    phalam vitto
```

URL il ith pala reethiyil ezhuthaam:

| URL il | Function inu kittunnath |
| --- | --- |
| `?churukki=1`, `true`, `on`, `yes` | `sheri` |
| `?churukki=0`, `false`, `off`, `no` | `thettu` |
| onnum kodutthillenkil | pathivu vila, ivide `thettu` |
| `?churukki=maybe`, athava kaali `?churukki=` | `422` pizha |

Valiya aksharamo cheriya aksharamo ennath prashnamalla: `true`, `True`, `TRUE` ellaam onnu thanne.

> **Kurippu**: URL il `sheri`, `thettu` ennu ezhuthiyaal pattilla. Ath Malpy code inu maathramulla
> vaakkukalaanu.

## Randu tharam parameters um orumich

Vilaasatthile parameters um thirachil parameters um ethra venamenkilum orumich upayogikkaam. Kramam
prashnamalla, FastAPI peru nokki thiricchariyum:

```
@app.edukku("/kadakal/{kada_id}/pookkal/{poovu_id}")
orumichu ith kadayile_poovu(kada_id: akkam, poovu_id: vaakku, niram: vaakku | onnumilla = onnumilla):
    {"kada_id": kada_id, "poovu_id": poovu_id, "niram": niram} vitto
```

`/kadakal/7/pookkal/thumba?niram=vella` thurannaal:

```json
{"kada_id":7,"poovu_id":"thumba","niram":"vella"}
```

## Nirbandhamaaya parameters

Pathivu vila kodutthaal aa parameter nirbandhamalla. Prathyekichoru vila venda, kodukkaatheyum irikkaam
ennu maathramaanenkil `onnumilla` vekkuka.

Nirbandhamaakkanamenkil pathivu vila **kodukkaathirikkuka**:

```
@app.edukku("/pookkal/{poovu_id}")
orumichu ith poovu_nokku(poovu_id: vaakku, niram: vaakku):
    {"poovu_id": poovu_id, "niram": niram} vitto
```

Ivide `niram` nirbandhamaanu. Athillaathe `/pookkal/thumba` thurannaal:

```json
{
  "detail": [
    {
      "type": "missing",
      "loc": [
        "query",
        "niram"
      ],
      "msg": "Field required",
      "input": null
    }
  ]
}
```

Thirachilil (`query`) `niram` venam, pakshe kittiyilla ennaanu ith parayunnath.

`/pookkal/thumba?niram=vella` ennu kodutthaal sheriyaakum:

```json
{"poovu_id":"thumba","niram":"vella"}
```

Moonnu tharavum orumich upayogikkaam:

```
@app.edukku("/pookkal/{poovu_id}")
orumichu ith poovu_nokku(
    poovu_id: vaakku, niram: vaakku, vidu: akkam = 0, ethra: akkam | onnumilla = onnumilla
):
    {"poovu_id": poovu_id, "niram": niram, "vidu": vidu, "ethra": ethra} vitto
```

Ivide moonnu thirachil parameters und:

* `niram`: nirbandham, `vaakku`.
* `vidu`: `akkam`, pathivu vila `0`.
* `ethra`: `akkam`, venamenkil maathram.

> **Kurippu**: [`Enum`](path-params.md#chila-vilakal-maathram-anuvadikkaam) ivideyum upayogikkaam,
> vilaasatthile parameters inu cheythathupole thanne.

## Churukkam

| Ezhutthu | Artham |
| --- | --- |
| `niram: vaakku` | nirbandham |
| `vidu: akkam = 0` | kodutthillenkil `0` |
| `niram: vaakku \| onnumilla = onnumilla` | venamenkil maathram |

**Aduttath**: [Chodyatthinte kaaryam](body.md)
