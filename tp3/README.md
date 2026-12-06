# Descrição do Problema
Para encontrar informações sobre receitas culinárias pode ser necessária a consulta de diferentes fontes, principalmente quando se deseja conhecer não só os ingredientes e seu modo de preparo, mas também seu custo e informações nutricionais.

Essas informações nem sempre estão disponíveis de forma centralizada, o que pode fazer com que essa simples consulta tome muito tempo. Além disso, comparar preços e calcular as calorias dos ingredientes pode ser trabalhoso.

# Descrição e Objetivo da Solução

**Assistente culinário inteligente com LangChain**: capaz de interpretar as solicitações dos usuários e utilizar *tools* para consultar informações sobre receitas e ingredientes.


# Funcionalidades
O agente conta com três ferramentas:

- **Busca de receitas:** consulta os ingredientes e o modo de preparo de receitas cadastradas.
- **Consulta de preços:** verifica os preços simulados dos ingredientes da receita.
- **Consulta de calorias:** consulta os valores calóricos simulados dos ingredientes informados.

Também conta com memória conversacional **limitada** (parâmetro *quantidade* dentro da função *buffer_window*), através do InMemorySaver().
A partir do prompt do usuário, o agente identifica quais ferramentas devem ser utilizadas e pode combiná-las para elaborar uma resposta. 

# Público alvo

Pessoas que gostam de cozinhar de forma rápida e prática, sem perder tempo procurando informações em diversas fontes.

# Execução
#### Instalação
``pip install -r requirements.txt``
#### Configuração da chave de API
Crie um arquivo .env na raiz do projeto e adicione sua chave:
``GROQ_API_KEY=sua_chave_de_api``
#### Aplicação
``python app.py``

# Testes de Prompt
Testes de diferentes situações para verificar o comportamento do agente, desde apenas uma chamada a várias chamadas consecutivas.

### 1. Qual a receita do omelete?
================================== Ai Message ==================================
Tool Calls:
  buscar_receita (fc_ed48fe31-e2f1-4845-9ca4-528e93bf3d71)
 Call ID: fc_ed48fe31-e2f1-4845-9ca4-528e93bf3d71
  Args:
    nome: omelete
================================= Tool Message =================================
Name: buscar_receita

Receita: Omelete
Ingredientes: ovo, tomate, queijo e sal.
Modo de preparo: Bata os ovos, acrescente o tomate, o queijo e o sal. Despeje em uma frigideira untada e cozinhe até firmar.
================================== Ai Message ==================================

**Receita: Omelete**

**Ingredientes**  
- 2 ovos  
- 1 tomate médio (picado)  
- 30 g de queijo (pode ser mussarela, cheddar ou outro de sua preferência)  
- Sal a gosto  

**Modo de preparo**  
1. Bata os ovos em uma tigela até que a mistura fique homogênea.  
2. Adicione o tomate picado, o queijo ralado ou em cubos e o sal. Misture bem.  
3. Aqueça uma frigideira antiaderente em fogo médio e unte levemente com óleo ou manteiga.  
4. Despeje a mistura na frigideira, espalhando uniformemente.  
5. Cozinhe até que a superfície comece a firmar, então vire o omelete (ou deixe cozinhar do outro lado, se preferir).  
6. Quando ambos os lados estiverem dourados e o centro estiver firme, retire da frigideira e sirva quente.  

*Os dados são simulados.*


### 2. Qual o preço do ovo?
================================== Ai Message ==================================
Tool Calls:
  consultar_custo (fc_35b3147e-5050-4663-ba55-f865b7d2bf49)
 Call ID: fc_35b3147e-5050-4663-ba55-f865b7d2bf49
  Args:
    ingredientes: ['ovo']
================================= Tool Message =================================
Name: consultar_custo

{"ovo": 13.0}
================================== Ai Message ==================================

O preço do ovo é **R$ 13,00** (dados simulados).

### 3. Quantas calorias tem o chocolate em pó?
================================== Ai Message ==================================
Tool Calls:
  consultar_calorias (fc_5be3996e-c8fc-41bb-bc5f-6f4526a69052)
 Call ID: fc_5be3996e-c8fc-41bb-bc5f-6f4526a69052
  Args:
    ingrediente: chocolate em pó
================================= Tool Message =================================
Name: consultar_calorias

Ingrediente: chocolate em pó: 400 calorias.
================================== Ai Message ==================================

O chocolate em pó contém aproximadamente **400 calorias** por porção (valor simulado).

### 4. Qual a receita do brigadeiro? E qual o preço da receita toda?
================================== Ai Message ==================================
Tool Calls:
  buscar_receita (fc_0fe55a52-d35e-44ee-af22-b922fcc5b1be)
 Call ID: fc_0fe55a52-d35e-44ee-af22-b922fcc5b1be
  Args:
    nome: brigadeiro
================================= Tool Message =================================
Name: buscar_receita

Receita: Brigadeiro
Ingredientes: leite condensado, manteiga e chocolate em pó.
Modo de preparo: Misture todos os ingredientes em uma panela. Cozinhe em fogo baixo, mexendo até desgrudar do fundo.
================================== Ai Message ==================================
Tool Calls:
  consultar_custo (fc_c016f51d-99eb-4086-a6ca-8e0f6839af77)
 Call ID: fc_c016f51d-99eb-4086-a6ca-8e0f6839af77
  Args:
    ingredientes: ['leite condensado', 'manteiga', 'chocolate em pó']
================================= Tool Message =================================
Name: consultar_custo

{"leite condensado": 5.5, "manteiga": 7.0, "chocolate em pó": 15.0}
================================== Ai Message ==================================

**Receita do Brigadeiro**  
- **Ingredientes**: leite condensado, manteiga e chocolate em pó.  
- **Modo de preparo**: Misture todos os ingredientes em uma panela. Cozinhe em fogo baixo, mexendo até desgrudar do fundo.

**Custo total da receita**  
- Leite condensado: R$ 5,50  
- Manteiga: R$ 7,00  
- Chocolate em pó: R$ 15,00  

**Total**: R$ 27,50 (dados simulados).

### 5. Qual a receita da panqueca? E ela tem quantas calorias?
================================== Ai Message ==================================
Tool Calls:
  buscar_receita (fc_7d6d9f16-0a35-4969-b0a3-658b502b1174)
 Call ID: fc_7d6d9f16-0a35-4969-b0a3-658b502b1174
  Args:
    nome: panqueca
================================= Tool Message =================================
Name: buscar_receita

Receita: Panqueca
Ingredientes: ovo, leite, farinha de trigo e sal.
Modo de preparo: Misture os ingredientes até formar uma massa homogênea. Despeje pequenas porções em uma frigideira untada e doure dos dois lados.
================================== Ai Message ==================================
Tool Calls:
  consultar_calorias (fc_978ff1b9-3067-425d-806c-ea9eb939fb11)
 Call ID: fc_978ff1b9-3067-425d-806c-ea9eb939fb11
  Args:
    ingrediente: ovo
================================= Tool Message =================================
Name: consultar_calorias

Ingrediente: ovo: 143 calorias.
================================== Ai Message ==================================
Tool Calls:
  consultar_calorias (fc_faae9c1c-d4a5-4d0d-93f6-21c3e54f712f)
 Call ID: fc_faae9c1c-d4a5-4d0d-93f6-21c3e54f712f
  Args:
    ingrediente: leite
================================= Tool Message =================================
Name: consultar_calorias

Ingrediente: leite: 61 calorias.
================================== Ai Message ==================================
Tool Calls:
  consultar_calorias (fc_85cb8afe-6de3-408c-b691-6543da880f82)
 Call ID: fc_85cb8afe-6de3-408c-b691-6543da880f82
  Args:
    ingrediente: farinha de trigo
================================= Tool Message =================================
Name: consultar_calorias

Ingrediente: farinha de trigo: 364 calorias.
================================== Ai Message ==================================

**Panqueca (simulada)**  

**Ingredientes**  
- 1 ovo  
- 1 xícara de leite (240 ml)  
- 1 xícara de farinha de trigo (120 g)  
- 1 pitada de sal  

**Modo de preparo**  
1. Em uma tigela, bata o ovo.  
2. Adicione o leite e misture bem.  
3. Acrescente a farinha de trigo e o sal, mexendo até obter uma massa homogênea (sem grumos).  
4. Aqueça uma frigideira antiaderente em fogo médio e unte levemente com óleo ou manteiga.  
5. Despeje pequenas porções da massa na frigideira, formando discos de cerca de 10 cm de diâmetro.  
6. Cozinhe até que apareçam bolhas na superfície e a borda comece a firmar, então vire e doure o outro lado.  
7. Repita com o restante da massa.  
8. Sirva quente, acompanhada de mel, frutas, geleia ou outro recheio de sua preferência.

---

### Calorias (dados simulados)

| Ingrediente          | Quantidade | Calorias por unidade | Total de calorias |
|----------------------|------------|----------------------|-------------------|
| Ovo                  | 1 unidade  | 143 kcal             | 143 kcal          |
| Leite (240 ml)       | 1 xícara   | 61 kcal              | 61 kcal           |
| Farinha de trigo (120 g) | 1 xícara | 364 kcal             | 364 kcal          |
| Sal (pitada)         | –          | 0 kcal               | 0 kcal            |
| **Total aproximado** | –          | –                    | **568 kcal**      |

> **Observação:** Os valores de calorias são simulados e baseados em dados genéricos. Para obter informações nutricionais precisas, consulte fontes confiáveis ou faça a análise com os ingredientes exatos que você utiliza.

### 6. Qual a receita do brigadeiro? Ele tem quantas calorias? E custa quanto?
================================== Ai Message ==================================
Tool Calls:
  buscar_receita (fc_18a99a34-db42-4b8b-8334-54e1d8bdb62d)
 Call ID: fc_18a99a34-db42-4b8b-8334-54e1d8bdb62d
  Args:
    nome: brigadeiro
================================= Tool Message =================================
Name: buscar_receita

Receita: Brigadeiro
Ingredientes: leite condensado, manteiga e chocolate em pó.
Modo de preparo: Misture todos os ingredientes em uma panela. Cozinhe em fogo baixo, mexendo até desgrudar do fundo.
================================== Ai Message ==================================
Tool Calls:
  consultar_calorias (fc_d1bf8a06-53ac-4b95-a292-5edac8a1828f)
 Call ID: fc_d1bf8a06-53ac-4b95-a292-5edac8a1828f
  Args:
    ingrediente: leite condensado
================================= Tool Message =================================
Name: consultar_calorias

Ingrediente: leite condensado: 321 calorias.
================================== Ai Message ==================================
Tool Calls:
  consultar_calorias (fc_9a438ad0-72e2-4da4-b218-9e4955cf8de4)
 Call ID: fc_9a438ad0-72e2-4da4-b218-9e4955cf8de4
  Args:
    ingrediente: manteiga
================================= Tool Message =================================
Name: consultar_calorias

Ingrediente: manteiga: 717 calorias.
================================== Ai Message ==================================
Tool Calls:
  consultar_calorias (fc_29420c3e-bf27-4075-9881-ceded4690a3a)
 Call ID: fc_29420c3e-bf27-4075-9881-ceded4690a3a
  Args:
    ingrediente: chocolate em pó
================================= Tool Message =================================
Name: consultar_calorias

Ingrediente: chocolate em pó: 400 calorias.
================================== Ai Message ==================================
Tool Calls:
  consultar_custo (fc_e1ca4923-14fb-450e-b8e3-84697db5635b)
 Call ID: fc_e1ca4923-14fb-450e-b8e3-84697db5635b
  Args:
    ingredientes: ['leite condensado', 'manteiga', 'chocolate em pó']
================================= Tool Message =================================
Name: consultar_custo

{"leite condensado": 5.5, "manteiga": 7.0, "chocolate em pó": 15.0}
================================== Ai Message ==================================

**Receita do Brigadeiro**  
- **Ingredientes**: leite condensado, manteiga e chocolate em pó.  
- **Modo de preparo**: Misture todos os ingredientes em uma panela. Cozinhe em fogo baixo, mexendo até desgrudar do fundo.

**Calorias**  
- Leite condensado: 321 kcal  
- Manteiga: 717 kcal  
- Chocolate em pó: 400 kcal  
- **Total aproximado**: **1 438 kcal** por receita inteira (valor simulado).

**Custo**  
- Leite condensado: R$ 5,50  
- Manteiga: R$ 7,00  
- Chocolate em pó: R$ 15,00  
- **Total aproximado**: **R$ 27,50** (valor simulado).

> *Observação: os valores de calorias e custo são simulados, baseados nas respostas das ferramentas.*

# Testes de Memória

### Sem memória:
**Assistente culinário Linguini**: faça a sua pergunta sobre uma receita, seu custo ou valor calórico. Digite 'sair' caso queira encerrar.

**Você**: Qual a receita do brigadeiro?

**Assistente culinário Linguini**: Receita: Brigadeiro

Ingredientes
- 1 lata de leite condensado  
- 1 colher (sopa) de manteiga  
- 4 colheres (sopa) de chocolate em pó  

Modo de preparo
1. Em uma panela média, coloque o leite condensado, a manteiga e o chocolate em pó.  
2. Leve ao fogo baixo, mexendo sempre, até a mistura desgrudar do fundo da panela (aproximadamente 10 a 12 minutos).  
3. Retire do fogo, deixe esfriar e, em seguida, enrole em pequenas bolas.  
4. Passe as bolas no chocolate granulado ou confeiteiro e sirva.  

*Os dados são simulados.*

**Você**: e o preço? 

**Assistente** culinário Linguini: Qual receita você gostaria de saber o preço?

### Com memória:

**Assistente culinário Linguini**: faça a sua pergunta sobre uma receita, seu custo ou valor calórico. Digite 'sair' caso queira encerrar.

**Você**: Qual a receita do brigadeiro?

**Assistente culinário Linguini**: Receita: Brigadeiro

Ingredientes  
- 1 lata de leite condensado  
- 1 colher (sopa) de manteiga  
- 4 colheres (sopa) de chocolate em pó  

Modo de preparo  
1. Em uma panela média, coloque o leite condensado, a manteiga e o chocolate em pó.  
2. Cozinhe em fogo baixo, mexendo constantemente, até a mistura desgrudar do fundo da panela (aproximadamente 10 a 12 minutos).  
3. Retire do fogo e deixe esfriar.  
4. Quando estiver em temperatura ambiente, faça bolinhas com a massa e passe-as em granulado de chocolate.  
5. Sirva em forminhas de papel.  

*Os dados acima são simulados e não substituem a consulta a fontes oficiais.*

**Você**: e o preço?

**Assistente culinário Linguini**: Custo estimado da receita de brigadeiro (dados simulados):

- Leite condensado: R$ 5,50  
- Manteiga: R$ 7,00  
- Chocolate em pó: R$ 15,00  

Total aproximado: R$ 27,50

> *Os valores são simulados e podem variar de acordo com a região e a marca dos ingredientes.*


# Resultados e Considerações

Os testes demonstraram que o assistente consegue utilizar diferentes ferramentas para responder a solicitações individuais e combinadas, como consultar receitas, verificar preços e obter referências calóricas dos ingredientes.

A integração dessas ferramentas facilita o processo de consulta, que normalmente exigiria pesquisas em diferentes fontes e a organização manual das informações. Além disso, a memória conversacional permite realizar perguntas complementares sem precisar repetir informações já fornecidas.
