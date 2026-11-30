"""A felső sáv „Súgó” panelének tartalma (műveleti leírás). Megjelenítés: bsp_guard.help_html."""

CIM = "Sofőrök havi összesítője"

BEVEZETO = (
    "Az app a jelenléti rendszerből exportált **CSV-ből** összesíti a sofőrök havi **ledolgozott napjait, "
    "szabadságát és táppénzét**, kiszámolja az **átlagos munkanapszámot** sofőrönként, és ha megadod a havi "
    "kilométert, a **napi átlagos futást (km/sofőrnap)**."
)

FEJEZETEK = [
    {
        "cim": "Tipikus menet",
        "szamozott": True,
        "pontok": [
            "A **Forrásfájl** részen töltsd fel a jelenléti ív CSV-exportját.",
            "Válaszd ki az **elszámolási hónapot**, és ha kell, írd be a havi összes megtett kilométert.",
            "Ellenőrizd a **névegyezéseket** és a **számításba bevont sofőröket**.",
            "Olvasd le a kártyákat; a részletek a **Sofőrönkénti összesítés** lenyílóban vannak.",
        ],
    },
    {
        "cim": "Jogcímek",
        "pontok": [
            "**Mun** = munkanap, **Szab** = szabadság, **Táp** = táppénz; a **HPih** és **Ünn** napokat ismeri, de "
            "nem összesíti.",
            "Egy dátum jogcímenként egyszer számít. Ha ugyanazon a napon Mun és Szab is van, mindkettőnél egy nap "
            "jelenik meg.",
            "Az éjszakai szakasz a CSV Nap oszlopának dátumához tartozik. A hónap közben belépő vagy kilépő sofőr egy "
            "főnek számít, nincs időarányosítás.",
        ],
    },
    {
        "cim": "Forrásfájl",
        "tipus": "lenyíló rész",
        "pontok": [
            "Jelenléti ív CSV (UTF-8 vagy Windows-1250 kódolás). A fejléc előtti jelentéssorokat átugorja, a hibás "
            "sorokat kihagyja és jelzi.",
        ],
    },
    {
        "cim": "Elszámolási hónap és kilométer",
        "tipus": "lenyíló rész",
        "pontok": [
            "**Elszámolási hónap**: a fájlban szereplő hónapok közül; alapból a legutolsó.",
            "**Havi összes megtett kilométer** (nem kötelező): ugyanarra a hónapra és a kiválasztott sofőrökre "
            "vonatkozzon. Ebből számol km/sofőrnapot.",
        ],
    },
    {
        "cim": "Névegyezések ellenőrzése",
        "tipus": "lenyíló rész",
        "pontok": [
            "Ha egy név csak kis-/nagybetűben vagy szóközben tér el, itt jelölheted, hogy **ugyanaz a személy**. "
            "Csak a jóváhagyott neveket vonja össze; más elírást nem ismer fel.",
        ],
    },
    {
        "cim": "Számításba bevont sofőrök",
        "tipus": "lenyíló rész",
        "pontok": [
            "Alapból bekerül, akinek van Mun, Szab vagy Táp napja. A lista szabadon módosítható.",
            "Alatta látszik a bevont és kizárt létszám, és a kizártak neve.",
        ],
    },
    {
        "cim": "Eredmény",
        "pontok": [
            "Kártyák: **ledolgozott sofőrnap**, **szabadság**, **táppénz** (nap); **átlag minden bevont sofőrre** és "
            "**csak a ténylegesen dolgozókra** (nap/fő); **átlagos napi futás** (km/sofőrnap = havi km / "
            "ledolgozott sofőrnap).",
            "**Adatellenőrzés és számítási szabályok**: több jogcímes napok, nem összesített jogcímek, kihagyott "
            "hibás sorok.",
            "**Sofőrönkénti összesítés**: munkanap, szabadság és táppénz sofőrönként.",
            "A kiválasztások és a kilométer csak az aktuális böngésző-munkamenetre szólnak.",
        ],
    },
]

LABLEC = ""
