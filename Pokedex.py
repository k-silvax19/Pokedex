import shutil
import textwrap
print(r"""
╔══════════════════════════════════════╗
║              P O K E D E X           ║
╚══════════════════════════════════════╝
- feito por Kauan Silva, github.com/k-silvax19 -
""")
pokemons = {
    "bulbasaur": {
        "numero": "#001",
        "nome": "Bulbasaur",
        "especie": "Pokemon Semente",
        "descricao": "Carrega uma semente nas costas desde o nascimento. Ela cresce usando nutrientes do corpo e luz solar, dando a Bulbasaur grande resistencia."
    },
    "ivysaur": {
        "numero": "#002",
        "nome": "Ivysaur",
        "especie": "Pokemon Semente",
        "descricao": "O botao em suas costas armazena energia solar. Quanto maior o botao, mais perto Ivysaur esta de evoluir."
    },
    "venusaur": {
        "numero": "#003",
        "nome": "Venusaur",
        "especie": "Pokemon Semente",
        "descricao": "A flor em suas costas absorve luz solar para liberar energia poderosa. Costuma permanecer parado como uma planta gigante."
    },
    "charmander": {
        "numero": "#004",
        "nome": "Charmander",
        "especie": "Pokemon Lagarto",
        "descricao": "A chama de sua cauda indica seu estado fisico e emocional. Se apagar, Charmander nao sobrevive."
    },
    "charmeleon": {
        "numero": "#005",
        "nome": "Charmeleon",
        "especie": "Pokemon Chama",
        "descricao": "Muito agressivo, gosta de batalhas dificeis. Sua chama fica mais intensa quando esta com raiva."
    },
    "charizard": {
        "numero": "#006",
        "nome": "Charizard",
        "especie": "Pokemon Chama",
        "descricao": "Voa pelos ceus lancando chamas extremamente quentes. So respeita treinadores fortes."
    },
    "squirtle": {
        "numero": "#007",
        "nome": "Squirtle",
        "especie": "Pokemon Tartaruga",
        "descricao": "Usa seu casco para defesa e para nadar com eficiencia. E inteligente e estrategico."
    },
    "wartortle": {
        "numero": "#008",
        "nome": "Wartortle",
        "especie": "Pokemon Tartaruga",
        "descricao": "Sua cauda peluda ajuda no equilibrio ao nadar. E conhecido por sua longevidade."
    },
    "blastoise": {
        "numero": "#009",
        "nome": "Blastoise",
        "especie": "Pokemon Marisco",
        "descricao": "Canhoes em seu casco disparam jatos de agua de alta pressao capazes de perfurar aco."
    },
    "caterpie": {
        "numero": "#010",
        "nome": "Caterpie",
        "especie": "Pokemon Minhoca",
        "descricao": "Cresce rapidamente ao se alimentar de folhas. Usa fios pegajosos para se proteger."
    },
    "metapod": {
        "numero": "#011",
        "nome": "Metapod",
        "especie": "Pokemon Casulo",
        "descricao": "Seu corpo endurece enquanto se prepara para evoluir. Quase nao se move."
    },
    "butterfree": {
        "numero": "#012",
        "nome": "Butterfree",
        "especie": "Pokemon Borboleta",
        "descricao": "Suas asas espalham pos venenosos e paralisantes durante o voo."
    },
    "weedle": {
        "numero": "#013",
        "nome": "Weedle",
        "especie": "Pokemon Inseto",
        "descricao": "Possui um ferrao venenoso na cabeca. Vive em florestas e campos."
    },
    "kakuna": {
        "numero": "#014",
        "nome": "Kakuna",
        "especie": "Pokemon Casulo",
        "descricao": "Permanece imovel enquanto seu corpo passa por mudancas internas."
    },
    "beedrill": {
        "numero": "#015",
        "nome": "Beedrill",
        "especie": "Pokemon Abelha Venenosa",
        "descricao": "Ataca em alta velocidade usando seus ferroes venenosos."
    },
    "pidgey": {
        "numero": "#016",
        "nome": "Pidgey",
        "especie": "Pokemon Pequeno Passaro",
        "descricao": "Comum em florestas e cidades. Prefere fugir a lutar."
    },
    "pidgeotto": {
        "numero": "#017",
        "nome": "Pidgeotto",
        "especie": "Pokemon Passaro",
        "descricao": "Defende seu territorio com coragem e voa grandes distancias."
    },
    "pidgeot": {
        "numero": "#018",
        "nome": "Pidgeot",
        "especie": "Pokemon Passaro",
        "descricao": "Suas asas poderosas permitem voos extremamente rapidos."
    },
    "rattata": {
        "numero": "#019",
        "nome": "Rattata",
        "especie": "Pokemon Rato",
        "descricao": "Extremamente adaptavel, vive em qualquer ambiente."
    },
    "raticate": {
        "numero": "#020",
        "nome": "Raticate",
        "especie": "Pokemon Rato",
        "descricao": "Seus dentes crescem continuamente e podem roer quase tudo."
    },
    "spearow": {
        "numero": "#021",
        "nome": "Spearow",
        "especie": "Pokemon Pequeno Passaro",
        "descricao": "Barulhento e agressivo, ataca em bandos."
    },
    "fearow": {
        "numero": "#022",
        "nome": "Fearow",
        "especie": "Pokemon Bico",
        "descricao": "Usa seu bico longo para cacar presas a distancia."
    },
    "ekans": {
        "numero": "#023",
        "nome": "Ekans",
        "especie": "Pokemon Cobra",
        "descricao": "Move-se silenciosamente para atacar suas presas."
    },
    "arbok": {
        "numero": "#024",
        "nome": "Arbok",
        "especie": "Pokemon Cobra",
        "descricao": "Os padroes em seu corpo assustam inimigos antes do ataque."
    },
    "pikachu": {
        "numero": "#025",
        "nome": "Pikachu",
        "especie": "Pokemon Rato",
        "descricao": "Armazena eletricidade nas bochechas e libera quando ameacado."
    },
    "raichu": {
        "numero": "#026",
        "nome": "Raichu",
        "especie": "Pokemon Rato",
        "descricao": "Pode liberar descargas eletricas extremamente fortes."
    },
    "sandshrew": {
        "numero": "#027",
        "nome": "Sandshrew",
        "especie": "Pokemon Rato",
        "descricao": "Enrola-se como uma bola para se proteger."
    },
    "sandslash": {
        "numero": "#028",
        "nome": "Sandslash",
        "especie": "Pokemon Rato",
        "descricao": "Suas garras sao afiadas e usadas em ataques rapidos."
    },
    "nidoran_f": {
        "numero": "#029",
        "nome": "Nidoran Femea",
        "especie": "Pokemon Venenoso",
        "descricao": "Pequena, mas possui toxinas perigosas."
    },
    "nidorina": {
        "numero": "#030",
        "nome": "Nidorina",
        "especie": "Pokemon Venenoso",
        "descricao": "E cuidadosa e protege seu grupo."
    },
    "nidoqueen": {
        "numero": "#031",
        "nome": "Nidoqueen",
        "especie": "Pokemon Broca",
        "descricao": "Possui grande forca e um instinto protetor."
    },
    "nidoran_m": {
        "numero": "#032",
        "nome": "Nidoran Macho",
        "especie": "Pokemon Venenoso",
        "descricao": "Muito agressivo e territorial."
    },
    "nidorino": {
        "numero": "#033",
        "nome": "Nidorino",
        "especie": "Pokemon Venenoso",
        "descricao": "Ataca usando seu chifre venenoso."
    },
    "nidoking": {
        "numero": "#034",
        "nome": "Nidoking",
        "especie": "Pokemon Broca",
        "descricao": "Usa forca bruta para dominar batalhas."
    },
    "clefairy": {
        "numero": "#035",
        "nome": "Clefairy",
        "especie": "Pokemon Fada",
        "descricao": "Raro e timido, aparece sob a lua cheia."
    },
    "clefable": {
        "numero": "#036",
        "nome": "Clefable",
        "especie": "Pokemon Fada",
        "descricao": "Move-se silenciosamente e raramente e visto."
    },
    "vulpix": {
        "numero": "#037",
        "nome": "Vulpix",
        "especie": "Pokemon Raposa",
        "descricao": "Nasce com uma cauda que se divide com o tempo."
    },
    "ninetales": {
        "numero": "#038",
        "nome": "Ninetales",
        "especie": "Pokemon Raposa",
        "descricao": "Muito inteligente e envolto em lendas antigas."
    },
    "jigglypuff": {
        "numero": "#039",
        "nome": "Jigglypuff",
        "especie": "Pokemon Balao",
        "descricao": "Seu canto faz qualquer um dormir profundamente."
    },
    "wigglytuff": {
        "numero": "#040",
        "nome": "Wigglytuff",
        "especie": "Pokemon Balao",
        "descricao": "Seu corpo e elastico e surpreendentemente resistente."
    },
    "zubat": {
        "numero": "#041",
        "nome": "Zubat",
        "especie": "Pokemon Morcego",
        "descricao": "Usa ecolalizacao para voar em cavernas escuras."
    },
    "golbat": {
        "numero": "#042",
        "nome": "Golbat",
        "especie": "Pokemon Morcego",
        "descricao": "Drena energia sugando o sangue das presas."
    },
    "oddish": {
        "numero": "#043",
        "nome": "Oddish",
        "especie": "Pokemon Erva",
        "descricao": "Enterra-se no solo durante o dia."
    },
    "gloom": {
        "numero": "#044",
        "nome": "Gloom",
        "especie": "Pokemon Erva",
        "descricao": "Libera um cheiro muito forte."
    },
    "vileplume": {
        "numero": "#045",
        "nome": "Vileplume",
        "especie": "Pokemon Flor",
        "descricao": "Espalha polen toxico ao redor."
    },
    "paras": {
        "numero": "#046",
        "nome": "Paras",
        "especie": "Pokemon Cogumelo",
        "descricao": "Os cogumelos em suas costas crescem lentamente."
    },
    "parasect": {
        "numero": "#047",
        "nome": "Parasect",
        "especie": "Pokemon Cogumelo",
        "descricao": "O fungo controla completamente seu corpo."
    },
    "venonat": {
        "numero": "#048",
        "nome": "Venonat",
        "especie": "Pokemon Inseto",
        "descricao": "Possui olhos grandes que detectam movimentos."
    },
    "venomoth": {
        "numero": "#049",
        "nome": "Venomoth",
        "especie": "Pokemon Venenoso",
        "descricao": "Suas asas espalham escamas toxicas."
    },
    "diglett": {
        "numero": "#050",
        "nome": "Diglett",
        "especie": "Pokemon Toupeira",
        "descricao": "Vive subterraneo e raramente e visto."
    },
    "dugtrio": {
        "numero": "#051",
        "nome": "Dugtrio",
        "especie": "Pokemon Toupeira",
        "descricao": "Tres Digletts trabalhando juntos."
    },
    "meowth": {
        "numero": "#052",
        "nome": "Meowth",
        "especie": "Pokemon Gato",
        "descricao": "Adora coisas brilhantes."
    },
    "persian": {
        "numero": "#053",
        "nome": "Persian",
        "especie": "Pokemon Gato",
        "descricao": "Elegante, mas temperamental."
    },
    "psyduck": {
        "numero": "#054",
        "nome": "Psyduck",
        "especie": "Pokemon Pato",
        "descricao": "Vive com dor de cabeca constante."
    },
    "golduck": {
        "numero": "#055",
        "nome": "Golduck",
        "especie": "Pokemon Pato",
        "descricao": "Excelente nadador."
    },
    "mankey": {
        "numero": "#056",
        "nome": "Mankey",
        "especie": "Pokemon Porco",
        "descricao": "Explode de raiva facilmente."
    },
    "primeape": {
        "numero": "#057",
        "nome": "Primeape",
        "especie": "Pokemon Porco",
        "descricao": "Furia constante e perigosa."
    },
    "growlithe": {
        "numero": "#058",
        "nome": "Growlithe",
        "especie": "Pokemon Cao",
        "descricao": "Leal e protetor."
    },
    "arcanine": {
        "numero": "#059",
        "nome": "Arcanine",
        "especie": "Pokemon Cao",
        "descricao": "Nobre e extremamente rapido."
    },
    "poliwag": {
        "numero": "#060",
        "nome": "Poliwag",
        "especie": "Pokemon Girino",
        "descricao": "Girino com padrao hipotico."
    },
    "poliwhirl": {
        "numero": "#061",
        "nome": "Poliwhirl",
        "especie": "Pokemon Girino",
        "descricao": "Usa espirais para confundir."
    },
    "poliwrath": {
        "numero": "#062",
        "nome": "Poliwrath",
        "especie": "Pokemon Girino",
        "descricao": "Forte lutador aquatico."
    },
    "abra": {
        "numero": "#063",
        "nome": "Abra",
        "especie": "Pokemon Psiquico",
        "descricao": "Teleporta para fugir."
    },
    "kadabra": {
        "numero": "#064",
        "nome": "Kadabra",
        "especie": "Pokemon Psiquico",
        "descricao": "Usa poderes psiquicos avancados."
    },
    "alakazam": {
        "numero": "#065",
        "nome": "Alakazam",
        "especie": "Pokemon Psiquico",
        "descricao": "Inteligencia extraordinaria."
    },
    "machop": {
        "numero": "#066",
        "nome": "Machop",
        "especie": "Pokemon Luta",
        "descricao": "Treina constantemente."
    },
    "machoke": {
        "numero": "#067",
        "nome": "Machoke",
        "especie": "Pokemon Luta",
        "descricao": "Forca impressionante."
    },
    "machamp": {
        "numero": "#068",
        "nome": "Machamp",
        "especie": "Pokemon Luta",
        "descricao": "Quatro bracos devastadores."
    },
    "bellsprout": {
        "numero": "#069",
        "nome": "Bellsprout",
        "especie": "Pokemon Flor",
        "descricao": "Planta carnivora."
    },
    "weepinbell": {
        "numero": "#070",
        "nome": "Weepinbell",
        "especie": "Pokemon Flor",
        "descricao": "Usa acido para capturar presas."
    },
    "victreebel": {
        "numero": "#071",
        "nome": "Victreebel",
        "especie": "Pokemon Flor",
        "descricao": "Predador vegetal."
    },
    "tentacool": {
        "numero": "#072",
        "nome": "Tentacool",
        "especie": "Pokemon Agua",
        "descricao": "Vive no mar."
    },
    "tentacruel": {
        "numero": "#073",
        "nome": "Tentacruel",
        "especie": "Pokemon Agua",
        "descricao": "Tentaculos venenosos."
    },
    "geodude": {
        "numero": "#074",
        "nome": "Geodude",
        "especie": "Pokemon Rocha",
        "descricao": "Corpo feito de pedra."
    },
    "graveler": {
        "numero": "#075",
        "nome": "Graveler",
        "especie": "Pokemon Rocha",
        "descricao": "Rola montanhas abaixo."
    },
    "golem": {
        "numero": "#076",
        "nome": "Golem",
        "especie": "Pokemon Rocha",
        "descricao": "Explosivo e resistente."
    },
    "ponyta": {
        "numero": "#077",
        "nome": "Ponyta",
        "especie": "Pokemon Cavalo",
        "descricao": "Cavalo de fogo."
    },
    "rapidash": {
        "numero": "#078",
        "nome": "Rapidash",
        "especie": "Pokemon Cavalo",
        "descricao": "Corre como o vento."
    },
    "slowpoke": {
        "numero": "#079",
        "nome": "Slowpoke",
        "especie": "Pokemon Lento",
        "descricao": "Extremamente lento."
    },
    "slowbro": {
        "numero": "#080",
        "nome": "Slowbro",
        "especie": "Pokemon Lento",
        "descricao": "Ganha inteligencia ao evoluir."
    },
    "magnemite": {
        "numero": "#081",
        "nome": "Magnemite",
        "especie": "Pokemon Magnetico",
        "descricao": "Pokemon magnetico."
    },
    "magneton": {
        "numero": "#082",
        "nome": "Magneton",
        "especie": "Pokemon Magnetico",
        "descricao": "Tres unidos em um."
    },
    "farfetchd": {
        "numero": "#083",
        "nome": "Farfetchd",
        "especie": "Pokemon Passaro",
        "descricao": "Usa alho-poro como arma."
    },
    "doduo": {
        "numero": "#084",
        "nome": "Doduo",
        "especie": "Pokemon Passaro",
        "descricao": "Duas cabecas, nenhuma voa."
    },
    "dodrio": {
        "numero": "#085",
        "nome": "Dodrio",
        "especie": "Pokemon Passaro",
        "descricao": "Corre em alta velocidade."
    },
    "seel": {
        "numero": "#086",
        "nome": "Seel",
        "especie": "Pokemon Foca",
        "descricao": "Foca brincalhona."
    },
    "dewgong": {
        "numero": "#087",
        "nome": "Dewgong",
        "especie": "Pokemon Foca",
        "descricao": "Elegante nadador gelado."
    },
    "grimer": {
        "numero": "#088",
        "nome": "Grimer",
        "especie": "Pokemon Lodo",
        "descricao": "Massa toxica."
    },
    "muk": {
        "numero": "#089",
        "nome": "Muk",
        "especie": "Pokemon Lodo",
        "descricao": "Poluicao viva."
    },
    "shellder": {
        "numero": "#090",
        "nome": "Shellder",
        "especie": "Pokemon Marisco",
        "descricao": "Molusco resistente."
    },
    "cloyster": {
        "numero": "#091",
        "nome": "Cloyster",
        "especie": "Pokemon Marisco",
        "descricao": "Casco extremamente duro."
    },
    "gastly": {
        "numero": "#092",
        "nome": "Gastly",
        "especie": "Pokemon Fantasma",
        "descricao": "Espirito gasoso."
    },
    "haunter": {
        "numero": "#093",
        "nome": "Haunter",
        "especie": "Pokemon Fantasma",
        "descricao": "Assustador e travesso."
    },
    "gengar": {
        "numero": "#094",
        "nome": "Gengar",
        "especie": "Pokemon Fantasma",
        "descricao": "Sombra maliciosa."
    },
    "onix": {
        "numero": "#095",
        "nome": "Onix",
        "especie": "Pokemon Rocha",
        "descricao": "Serpente de pedra."
    },
    "drowzee": {
        "numero": "#096",
        "nome": "Drowzee",
        "especie": "Pokemon Psiquico",
        "descricao": "Se alimenta de sonhos."
    },
    "hypno": {
        "numero": "#097",
        "nome": "Hypno",
        "especie": "Pokemon Psiquico",
        "descricao": "Controla mentes."
    },
    "krabby": {
        "numero": "#098",
        "nome": "Krabby",
        "especie": "Pokemon Caranguejo",
        "descricao": "Caranguejo forte."
    },
    "kingler": {
        "numero": "#099",
        "nome": "Kingler",
        "especie": "Pokemon Caranguejo",
        "descricao": "Pinça devastadora."
    },
    "voltorb": {
        "numero": "#100",
        "nome": "Voltorb",
        "especie": "Pokemon Bola",
        "descricao": "Parece uma Pokebola."
    },
    "electrode": {
        "numero": "#101",
        "nome": "Electrode",
        "especie": "Pokemon Bola",
        "descricao": "Explode facilmente."
    },
    "exeggcute": {
        "numero": "#102",
        "nome": "Exeggcute",
        "especie": "Pokemon Ovo",
        "descricao": "Grupo de ovos vivos."
    },
    "exeggutor": {
        "numero": "#103",
        "nome": "Exeggutor",
        "especie": "Pokemon Coco",
        "descricao": "Arvore tropical ambulante."
    },
    "cubone": {
        "numero": "#104",
        "nome": "Cubone",
        "especie": "Pokemon Osso",
        "descricao": "Usa o cranio da mae."
    },
    "marowak": {
        "numero": "#105",
        "nome": "Marowak",
        "especie": "Pokemon Osso",
        "descricao": "Guerreiro solitario."
    },
    "hitmonlee": {
        "numero": "#106",
        "nome": "Hitmonlee",
        "especie": "Pokemon Luta",
        "descricao": "Mestre dos chutes."
    },
    "hitmonchan": {
        "numero": "#107",
        "nome": "Hitmonchan",
        "especie": "Pokemon Luta",
        "descricao": "Especialista em socos."
    },
    "lickitung": {
        "numero": "#108",
        "nome": "Lickitung",
        "especie": "Pokemon Lingua",
        "descricao": "Lingua enorme."
    },
    "koffing": {
        "numero": "#109",
        "nome": "Koffing",
        "especie": "Pokemon Gas",
        "descricao": "Gas toxico flutuante."
    },
    "weezing": {
        "numero": "#110",
        "nome": "Weezing",
        "especie": "Pokemon Gas",
        "descricao": "Dois corpos poluentes."
    },
    "rhyhorn": {
        "numero": "#111",
        "nome": "Rhyhorn",
        "especie": "Pokemon Rinoceronte",
        "descricao": "Corre sem parar."
    },
    "rhydon": {
        "numero": "#112",
        "nome": "Rhydon",
        "especie": "Pokemon Rinoceronte",
        "descricao": "Corpo blindado."
    },
    "chansey": {
        "numero": "#113",
        "nome": "Chansey",
        "especie": "Pokemon Ovo",
        "descricao": "Gentil e curadora."
    },
    "tangela": {
        "numero": "#114",
        "nome": "Tangela",
        "especie": "Pokemon Videira",
        "descricao": "Cipos vivos."
    },
    "kangaskhan": {
        "numero": "#115",
        "nome": "Kangaskhan",
        "especie": "Pokemon Kangaroo",
        "descricao": "Protetora maternal."
    },
    "horsea": {
        "numero": "#116",
        "nome": "Horsea",
        "especie": "Pokemon Dragao-marinho",
        "descricao": "Pequeno dragao-marinho."
    },
    "seadra": {
        "numero": "#117",
        "nome": "Seadra",
        "especie": "Pokemon Dragao-marinho",
        "descricao": "Usa jatos de agua."
    },
    "goldeen": {
        "numero": "#118",
        "nome": "Goldeen",
        "especie": "Pokemon Peixe",
        "descricao": "Peixe gracioso."
    },
    "seaking": {
        "numero": "#119",
        "nome": "Seaking",
        "especie": "Pokemon Peixe",
        "descricao": "Nada contra correntes."
    },
    "staryu": {
        "numero": "#120",
        "nome": "Staryu",
        "especie": "Pokemon Estrela",
        "descricao": "Brilha no mar."
    },
    "starmie": {
        "numero": "#121",
        "nome": "Starmie",
        "especie": "Pokemon Estrela",
        "descricao": "Misterioso e alienigena."
    },
    "mr_mime": {
        "numero": "#122",
        "nome": "Mr. Mime",
        "especie": "Pokemon Mimo",
        "descricao": "Cria barreiras invisiveis."
    },
    "scyther": {
        "numero": "#123",
        "nome": "Scyther",
        "especie": "Pokemon Inseto",
        "descricao": "Inseto com laminas."
    },
    "jynx": {
        "numero": "#124",
        "nome": "Jynx",
        "especie": "Pokemon Humanide",
        "descricao": "Dancarina psiquica."
    },
    "electabuzz": {
        "numero": "#125",
        "nome": "Electabuzz",
        "especie": "Pokemon Eletrico",
        "descricao": "Energia eletrica pura."
    },
    "magmar": {
        "numero": "#126",
        "nome": "Magmar",
        "especie": "Pokemon Fogo",
        "descricao": "Corpo em chamas."
    },
    "pinsir": {
        "numero": "#127",
        "nome": "Pinsir",
        "especie": "Pokemon Inseto",
        "descricao": "Besouro lutador."
    },
    "tauros": {
        "numero": "#128",
        "nome": "Tauros",
        "especie": "Pokemon Touro",
        "descricao": "Touro furioso."
    },
    "magikarp": {
        "numero": "#129",
        "nome": "Magikarp",
        "especie": "Pokemon Peixe",
        "descricao": "Fraco, mas persistente."
    },
    "gyarados": {
        "numero": "#130",
        "nome": "Gyarados",
        "especie": "Pokemon Dragao",
        "descricao": "Furia dos mares."
    },
    "lapras": {
        "numero": "#131",
        "nome": "Lapras",
        "especie": "Pokemon Tartaruga",
        "descricao": "Gentil e majestoso."
    },
    "ditto": {
        "numero": "#132",
        "nome": "Ditto",
        "especie": "Pokemon Copia",
        "descricao": "Copia qualquer Pokemon."
    },
    "eevee": {
        "numero": "#133",
        "nome": "Eevee",
        "especie": "Pokemon Evolucao",
        "descricao": "Evolucao variavel."
    },
    "vaporeon": {
        "numero": "#134",
        "nome": "Vaporeon",
        "especie": "Pokemon Agua",
        "descricao": "Forma aquatica do Eevee."
    },
    "jolteon": {
        "numero": "#135",
        "nome": "Jolteon",
        "especie": "Pokemon Eletrico",
        "descricao": "Velocidade eletrica."
    },
    "flareon": {
        "numero": "#136",
        "nome": "Flareon",
        "especie": "Pokemon Fogo",
        "descricao": "Poder de fogo intenso."
    },
    "porygon": {
        "numero": "#137",
        "nome": "Porygon",
        "especie": "Pokemon Digital",
        "descricao": "Pokemon digital."
    },
    "omanyte": {
        "numero": "#138",
        "nome": "Omanyte",
        "especie": "Pokemon Fossil",
        "descricao": "Fossil revivido."
    },
    "omastar": {
        "numero": "#139",
        "nome": "Omastar",
        "especie": "Pokemon Fossil",
        "descricao": "Predador pre-historico."
    },
    "kabuto": {
        "numero": "#140",
        "nome": "Kabuto",
        "especie": "Pokemon Fossil",
        "descricao": "Casco ancestral."
    },
    "kabutops": {
        "numero": "#141",
        "nome": "Kabutops",
        "especie": "Pokemon Fossil",
        "descricao": "Cacador veloz."
    },
    "aerodactyl": {
        "numero": "#142",
        "nome": "Aerodactyl",
        "especie": "Pokemon Pterossauro",
        "descricao": "Feroz e antigo."
    },
    "snorlax": {
        "numero": "#143",
        "nome": "Snorlax",
        "especie": "Pokemon Sonolento",
        "descricao": "Dorminhoco gigante."
    },
    "articuno": {
        "numero": "#144",
        "nome": "Articuno",
        "especie": "Pokemon Legendario",
        "descricao": "Ave lendaria do gelo."
    },
    "zapdos": {
        "numero": "#145",
        "nome": "Zapdos",
        "especie": "Pokemon Legendario",
        "descricao": "Ave lendaria eletrica."
    },
    "moltres": {
        "numero": "#146",
        "nome": "Moltres",
        "especie": "Pokemon Legendario",
        "descricao": "Ave lendaria do fogo."
    },
    "dratini": {
        "numero": "#147",
        "nome": "Dratini",
        "especie": "Pokemon Dragao",
        "descricao": "Dragao jovem."
    },
    "dragonair": {
        "numero": "#148",
        "nome": "Dragonair",
        "especie": "Pokemon Dragao",
        "descricao": "Elegante e mistico."
    },
    "dragonite": {
        "numero": "#149",
        "nome": "Dragonite",
        "especie": "Pokemon Dragao",
        "descricao": "Dragao bondoso e poderoso."
    },
    "mew" : {
        "numero": "#151",
        "nome": "Mew",
        "especie": "Pokemon Mistico",
        "descricao": "Pokemon raro e misterioso."
    },
    "mewtwo": {
        "numero": "#150",
        "nome": "Mewtwo",
        "especie": "Pokemon Lendario",
        "descricao": "Criado por ciencia, incrivelmente forte."
    }
}

def largura_terminal(padrao=70):
    try:
        return min(shutil.get_terminal_size().columns, 90)
    except:
        return padrao

def linha(ch="═"):
    return ch * largura_terminal()

def mostrar_pokemon(pokemon):
    w = largura_terminal()
    print("\n" + linha("═"))
    print(f"{pokemon['numero']}  •  {pokemon['nome']}".center(w))
    print(linha("═"))
    print(f"Espécie: {pokemon['especie']}")
    print(linha("─"))

    desc = textwrap.fill(pokemon["descricao"], width=w)
    print("Descrição:")
    print(desc)

    print(linha("═") + "\n")

nome = input("Digite o nome do Pokemon: ").lower()

if nome in pokemons:
    pokemon = pokemons[nome]
    mostrar_pokemon(pokemon)
else:
    print("\n" + linha("─"))
    print("Pokemon nao encontrado!")
    print(linha("─") + "\n")

while True:
    try:
        loop = input("Deseja buscar outro pokemon? (s/n): ").lower()
    except EOFError:
        print("\n" + linha("═"))
        print("Ate logo!".center(largura_terminal()))
        print(linha("═"))
        break
    
    if loop == 's':
        try:
            nome = input("Digite o nome do Pokemon: ").lower()
            if nome in pokemons:
                pokemon = pokemons[nome]
                mostrar_pokemon(pokemon)
            else:
                print("\n" + linha("─"))
                print("Pokemon nao encontrado!")
                print(linha("─") + "\n")
        except EOFError:
            print("\n" + linha("═"))
            print("Ate logo!".center(largura_terminal()))
            print(linha("═"))
            break
    else:
        print("\n" + linha("═"))
        print("Ate logo!".center(largura_terminal()))
        print(linha("═"))
        break
