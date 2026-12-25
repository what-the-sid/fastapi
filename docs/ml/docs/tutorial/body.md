# Chodyatthinte kaaryam (Request Body)

> Ith FastAPI yude [Request Body](https://fastapi.tiangolo.com/tutorial/body/) enna page simple
> Malayalatthil aakkiyathaanu. Aadyam [Thirachil parameters](query-params.md) vaayikkuka.

Ithuvare vivaram ayachath URL il aanu. Pakshe oru order pole kooduthal vivaram ayakkaan URL pora.
Angane varumbol vivaram chodyatthinte koode vere ayakkum. Athine **kaaryam** (body) ennu vilikkum.

Oru katthu pole: URL cover inu purathe vilaasam, kaaryam cover inullile katthu.

* **Chodyatthinte kaaryam** (request body): client API kk ayakkunna vivaram.
* **Utharatthinte kaaryam** (response body): API client inu ayakkunna vivaram.

API mikkappozhum utharatthil kaaryam ayakkum. Pakshe client eppozhum kaaryam ayakkanamennilla; chilappol
oru vilaasam chodikkunnathe ullu.

> **Kurippu**
>
> Vivaram ayakkaan `POST` (*kodukku*), `PUT` (*maattu*), `PATCH` (*thiruthu*), `DELETE` (*kalayu*)
> ivayil onnu upayogikkuka. Ettavum saadhaaranam `POST` aanu. `GET` (*edukku*) il kaaryam
> ayakkaathirikkunnathaanu nallath: docs il ath kaanilla, idaykkulla chila servers ath kadatthi vidilla.

## Ethu vivaram venamennu parayaam

Kaaryatthil enthokke venamennu parayaan oru **maathruka** (model) undaakkanam. Athinu
[Pydantic](https://pydantic.dev/docs/) ile `Maathruka` (`BaseModel`) konduvaa:

```
fastapi il ninnu FastAPI konduvaa
pydantic il ninnu Maathruka konduvaa


tharam Order(Maathruka):
    poovu: vaakku
    ennam: akkam
    vila: dasamsham
    kizhivu: dasamsham | onnumilla = onnumilla


app FastAPI() aanu


@app.kodukku("/orders/")
orumichu ith order_cheyyu(order: Order):
    order vitto
```

`tharam Order(Maathruka):` ennaal "`Order` enna maathruka" ennaanu. Athinu thaazhe oro kolavum (field)
athinte inavum ezhuthi:

| Kolam | Enthaanu | Nirbandhamaano |
| --- | --- | --- |
| `poovu` | poovinte peru | athe |
| `ennam` | ethra ennam | athe |
| `vila` | orennatthinte vila | athe |
| `kizhivu` | kuraykkunna thuka | alla, kaaranam pathivu vila `onnumilla` aanu |

Thirachil parameters pole thanne: pathivu vila undenkil nirbandhamalla, illenkil nirbandhamaanu.

Athukond ee JSON sheriyaanu:

```json
{
    "poovu": "thumba",
    "ennam": 5,
    "vila": 10.0,
    "kizhivu": 4.5
}
```

`kizhivu` illaattha ithum sheriyaanu:

```json
{
    "poovu": "thumba",
    "ennam": 5,
    "vila": 10.0
}
```

## Parameter aayi kodukkuka

Vazhiyude function il `order: Order` ennu ezhuthi. Athrayum mathi, chodyatthinte kaaryam ivide `order`
aayi kittum.

## Order ayachu nokkaam

Browser il URL thurannaal `GET` chodyam maathrame pokoo, athukond ithinu docs upayogikkaam. Server
`fastapi dev main.mal` kond odikkuka, ennitt:

1. [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) thurakkuka.
2. `POST /orders/` enna variyil amartthuka.
3. **Try it out** amartthuka.
4. Petti yil ulla JSON maatti mukalilethu pole oru order ezhuthuka.
5. **Execute** amartthuka.

Thaazhe **Response body** yil ningalude order thirich vannath kaanaam:

```json
{
  "poovu": "thumba",
  "ennam": 5,
  "vila": 10.0,
  "kizhivu": 4.5
}
```

## FastAPI enthokke cheythu

`order: Order` ennu maathram ezhuthiyappol, **FastAPI**:

* chodyatthinte kaaryam JSON aayi vaayichu.
* vendidatth inam maatti. Udaaharanam: `"5"` ennu ayachaalum `ennam` `5` aakum.
* ellaam sheriyaano ennu parishodhichu.
* `order` enna parameter il vivaram thannu.
* maathrukayude vivaranam docs il cherthu ([JSON Schema](https://json-schema.org) aayi).

Thettaaya order ayachaalo? `ennam` vaakkaayum `vila` illaatheyum onnu nokkaam:

```json
{"poovu": "thumba", "ennam": "anchu"}
```

Randu pizhayum orumich kaanikkum:

```json
{
  "detail": [
    {
      "type": "int_parsing",
      "loc": ["body", "ennam"],
      "msg": "Input should be a valid integer, unable to parse string as an integer",
      "input": "anchu"
    },
    {
      "type": "missing",
      "loc": ["body", "vila"],
      "msg": "Field required",
      "input": {"poovu": "thumba", "ennam": "anchu"}
    }
  ]
}
```

`loc` il `body` ennu kandaal pizha kaaryatthilaanu. Ivide `ennam` samkhyayalla, `vila` kittiyumilla.

## Docs il kaanaam

Maathrukayude roopam docs il thaniye varum. Ee chithrangal FastAPI yude original page il ninnaanu,
athukond perukal vyathyaasam und:

![Maathruka docs il](https://fastapi.tiangolo.com/img/tutorial/body/image01.png)

![Vazhiyude docs](https://fastapi.tiangolo.com/img/tutorial/body/image02.png)

> **Kurippu**: Python il ezhuthumbol, maathrukayile kolangal editor thaniye kaanich tharum. `.mal` files
> inu ath ippol illa.

## Maathruka upayogikkaam

Function inullil oro kolavum `order.poovu`, `order.ennam` ennokke edukkaam. Aake thuka kandupidikkaam:

```
@app.kodukku("/orders/")
orumichu ith order_cheyyu(order: Order):
    phalam order.model_dump() aanu
    aake order.ennam * order.vila aanu
    order.kizhivu aanengil:
        aake aake - order.kizhivu aanu
    phalam["aake"] aake aanu
    phalam vitto
```

`order.model_dump()` maathrukaye oru `dict` aakkum. Athil namukk `aake` cherkkaam.

Mukalile aadyatthe order ayachaal, `5 * 10 - 4.5` kanakkaakki ith tharum:

```json
{"poovu":"thumba","ennam":5,"vila":10.0,"kizhivu":4.5,"aake":45.5}
```

> **Kurippu**: ithinu thaazheyulla udaaharanangalil `Order` maathruka mukalilethu thanne. Vazhi maathram
> maattiyaal mathi.

## Kaaryavum vilaasatthile parameters um orumich

Oru pazhaya order maattaan, ethu order aanennu vilaasatthilum puthiya vivaram kaaryatthilum ayakkaam:

```
@app.maattu("/orders/{order_id}")
orumichu ith order_maattu(order_id: akkam, order: Order):
    {"order_id": order_id, **order.model_dump()} vitto
```

`**` ennath aa `dict` il ullathellaam ivide cherkkum.

## Moonnum orumich

Kaaryam, vilaasatthile parameter, thirachil parameter: moonnum orumich upayogikkaam.

```
@app.maattu("/orders/{order_id}")
orumichu ith order_maattu(order_id: akkam, order: Order, kurippu: vaakku | onnumilla = onnumilla):
    phalam {"order_id": order_id, **order.model_dump()} aanu
    kurippu aanengil:
        phalam["kurippu"] kurippu aanu
    phalam vitto
```

Oronnum evide ninnu edukkanamennu FastAPI ingane theerumaanikkum:

| Parameter | Evide ninnu | Enthukond |
| --- | --- | --- |
| `order_id` | vilaasam | `{order_id}` ennu vilaasatthil und |
| `order` | kaaryam | inam oru maathrukayaanu |
| `kurippu` | thirachil (`?kurippu=vegam`) | `vaakku`, `akkam` polulla lalithamaaya inam |

## Kolangalude peru shraddhikkuka

> **Shraddhikkuka**
>
> Chila vaakkukal Malpy FastAPI yude perukalaayi maattum. Udaaharanam: `vivaram` eppozhum `detail`
> aakum. Athukond `vivaram: vaakku` enna kolam ezhuthiyaal, client `detail` ennu ayakkendi varum.
>
> Pakaram `kurippu` polulla vere peru edukkuka. Ee vaakkukalude list
> [README yil](../../../../README.md#words-you-will-see) und.

## Churukkam

* Kaaryatthinu oru **maathruka** undaakkuka: `tharam Order(Maathruka):`.
* Vazhiyude function il ath parameter aakkuka: `order: Order`.
* Vaayikkunnathum parishodhikkunnathum docs undaakkunnathum FastAPI cheyyum.
* Parishodhich nokkaan `/docs` ile **Try it out** upayogikkuka.

Ithellaam cherttha oru cheriya pookkada API [ivide](../../../../examples/main.mal) und. Athil puthiyathaayi
onnu maathrame ullu: `eriyu HTTPKuzhappam(avastha_code=404, vivaram="...")`. Client chodicha poovu
kadayil illenkil, `404` (kandilla) enna pizha ayakkaanaanu ath.
