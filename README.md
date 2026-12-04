# Smart Fish PRO — Plataforma de Monitoramento Inteligente para Aquicultura 4.0

O Smart Fish PRO é uma solução integrada de Internet das Coisas (IoT), computação em nuvem e inteligência artificial voltada para a modernização e mitigação de riscos na piscicultura de água doce. O projeto combina telemetria física, modelagem matemática via Gêmeo Digital, persistência em tempo real e assistência agronômica orientada por IA.

---

## 1. Contexto e Problemática

A piscicultura continental brasileira, em especial o cultivo de tilápias, enfrenta desafios críticos relacionados à gestão da qualidade da água. Parâmetros como potencial hidrogeniônico (pH), temperatura e concentração de oxigênio dissolvido flutuam ao longo do dia devido a ciclos fotossintéticos de fitoplâncton e variações climáticas.

Na operação tradicional, a medição desses índices costuma ser manual, intermitente e dependente de reagentes químicos de bancada. Essa defasagem temporal impede ações corretivas imediatas em momentos de anóxia (queda abrupta de oxigênio) ou picos de acidez, resultando em:

- Queda drástica da conversão alimentar e ganho de peso dos alevinos;
- Aumento da susceptibilidade a patógenos e doenças branquiais;
- Episódios severos de mortalidade em massa de lotes inteiros;
- Prejuízos financeiros imprevistos e redução da margem de lucro do produtor.

---

## 2. A Solução Proposta

Desenvolvido para atender às demandas de digitalização agroindustrial (Demanda SAGA SENAI 11511), o Smart Fish PRO automatiza o ciclo de coleta, processamento, visualização e diagnóstico das variáveis do tanque através de quatro pilares:

1. **Camada de Coleta Física (IoT):** Microcontrolador ESP32 integrado a um módulo condicionador e eletrodo analógico de pH, enviando medições reais diretamente para a nuvem via Wi-Fi.
2. **Gêmeo Digital (Digital Twin):** Motor estocástico e circadiano em Python que complementa as leituras físicas, calculando o comportamento biológico da temperatura da água e da solubilidade do oxigênio dissolvido, unificando os registros na nuvem.
3. **Infraestrutura em Nuvem (BaaS):** Banco de dados relacional PostgreSQL hospedado no Supabase, provendo endpoints REST seguros e canais WebSockets (Supabase Realtime) para transmissão de dados em baixa latência.
4. **Aplicação Móvel e Web com IA:** Aplicativo construído em React Native e Expo que exibe dashboards dinâmicos, dispara alertas visuais de criticidade, gera laudos técnicos semanais em PDF e integra o "Biólogo Virtual" — assistente baseado no modelo Google Gemini 2.5 Flash alimentado com os dados reais do tanque.

---

## 3. Arquitetura do Sistema e Fluxo de Dados

O ecossistema opera de maneira distribuída:

```text
[ Sensor de pH ] ---> [ ESP32 DevKit V1 ] --(HTTP POST)--> [ Supabase (PostgreSQL) ]
                                                                   ^          |
[ Gêmeo Digital (Python) ] ---------(Modelagem/Update)-------------+          |
                                                                              | (WebSockets Realtime)
                                                                              v
                                                          [ SmartFishApp (React Native) ]
                                                                      |
                                                          [ Google Gemini 2.5 Flash ]
```

### Limiares Zootécnicos Adotados (Base Técnica Embrapa)

- **pH:** Faixa ideal de `6.5` a `8.5`. Fora dessa faixa, aciona alerta de estresse metabólico ou toxicidade por amônia.
- **Temperatura:** Faixa ideal de `20.0 °C` a `29.0 °C`.
- **Oxigênio Dissolvido (O₂):** Concentração segura `>= 4.0 mg/L`. Valores inferiores a `4.0 mg/L` acionam estado de emergência (risco iminente de asfixia).

---

## 4. Tecnologias Utilizadas

### Hardware e Firmware
- Microcontrolador `DOIT ESP32 DEVKIT V1` (Wi-Fi 2.4 GHz)
- Sensor Analógico de pH com Eletrodo Combinado BNC
- Firmware desenvolvido em C/C++ (Arduino Framework)

### Backend e Simulação
- Python 3.10+ (bibliotecas `supabase-py`, `numpy`)
- Banco de Dados PostgreSQL gerenciado via Supabase
- Protocolos: HTTP REST (PostgREST) e WebSockets (Realtime)
- Testes de carga e estresse com Locust

### Front-end e Inteligência Artificial
- React Native com Expo SDK 52 e Expo Router (roteamento baseado em arquivos)
- TypeScript
- Visualização de dados: `react-native-chart-kit`
- Relatórios e Laudos: `expo-print` e `expo-sharing`
- IA Generativa: Google Gemini 2.5 Flash via `@google/generative-ai`

---

## 5. Estrutura de Diretórios

```text
smartfishapp-projeto-integrador/
├── app/                        # Telas e rotas do aplicativo (Expo Router)
│   ├── (tabs)/                 # Navegação por abas (Home, Histórico, Chat)
│   │   ├── index.tsx           # Dashboard principal com métricas e gráficos
│   │   ├── explore.tsx         # Auditoria filtrável e exportação de PDF
│   │   └── chat.tsx            # Interface do Biólogo Virtual (IA)
│   ├── _layout.tsx             # Configuração global de layout e navegação
│   └── modal.tsx               # Janelas modais contextuais
├── components/                 # Componentes reutilizáveis da interface
├── constants/                  # Cores, fontes e definições globais
├── context/                    # Contextos React (Gerenciamento do Tema Claro/Escuro)
├── firmware/                   # Código-fonte para gravação no ESP32 (.ino / .cpp)
├── scripts/                    # Scripts utilitários e testes
│   ├── simulacao.py            # Gêmeo Digital (Simulação Circadiana de Temperatura e O2)
│   └── locustfile.py           # Cenários de teste de estresse de requisições
├── services/                   # Integrações com APIs externas (Supabase e Gemini)
├── package.json                # Dependências do ecossistema Node.js
└── README.md                   # Documentação central do projeto
```

---

## 6. Instalação e Execução

### Pré-requisitos
- Node.js versão 18 ou superior
- Python versão 3.10 ou superior
- Gerenciador de pacotes `npm` ou `yarn`
- Conta e projeto configurados no Supabase
- Chave de API do Google Gemini

### 6.1. Configuração das Variáveis de Ambiente

Na raiz da pasta do aplicativo móvel (`app/`), crie um arquivo `.env` com as seguintes credenciais:

```env
EXPO_PUBLIC_SUPABASE_URL=[https://seu-projeto.supabase.co](https://seu-projeto.supabase.co)
EXPO_PUBLIC_SUPABASE_ANON_KEY=sua-chave-anon-publica
EXPO_PUBLIC_GEMINI_API_KEY=sua-chave-api-google-gemini
```

### 6.2. Execução da Aplicação Mobile / Web

1. Clone o repositório:

```bash
git clone [https://github.com/seu-usuario/smartfishapp-projeto-integrador.git](https://github.com/seu-usuario/smartfishapp-projeto-integrador.git)
cd smartfishapp-projeto-integrador
```

2. Instale as dependências:

```bash
npm install
```

3. Inicie o servidor do Expo:

```bash
npx expo start
```

- Pressione `w` no terminal para abrir no navegador web;
- Ou utilize o aplicativo **Expo Go** em um dispositivo físico (Android/iOS) escaneando o QR Code exibido.

### 6.3. Execução do Gêmeo Digital (Python)

Para alimentar o banco de dados com leituras dinâmicas complementares em ambiente de desenvolvimento ou teste:

1. Navegue até a pasta de scripts e instale a dependência do Supabase:

```bash
pip install supabase
```

2. Execute o simulador:

```bash
python scripts/simulacao.py
```

### 6.4. Configuração do Firmware (ESP32)

1. Abra o arquivo do firmware na Arduino IDE;
2. Configure a placa como `DOIT ESP32 DEVKIT V1`;
3. No arquivo de configuração do firmware, insira o SSID e a senha da sua rede Wi-Fi (2.4 GHz), além da URL e chave Anon do Supabase;
4. Conecte o pino analógico do sensor de pH ao pino `GPIO 34 (D34)` do microcontrolador;
5. Realize a compilação e faça o upload para a placa.

---

## 7. Resultados e Validações Técnicas

- **Consistência em Tempo Real:** Sincronização via WebSockets com tempo médio de atualização na interface inferior a 1 segundo após a gravação da telemetria.
- **Testes de Carga:** Validação com Locust atingindo centenas de requisições concorrentes sem falhas de banco e latência média estabilizada em ~239 ms.
- **Auditoria e Laudos:** Exportação de laudos técnicos em PDF com cálculo automatizado de médias móveis, identificação de anomalias e histórico de medições.
- **Diagnóstico Contextualizado:** O Biólogo Virtual processa com precisão situações de crise (como queda combinada de pH e oxigênio), recomendando procedimentos zootécnicos como aeração de emergência e calagem.

---

## 8. Desenvolvedores do Projeto

Projeto desenvolvido como Trabalho de Conclusão / Projeto Integrador do curso de Análise e Desenvolvimento de Sistemas — SENAI Taubaté:

- **Daniel Fonseca da Silva** — Engenharia de Hardware (IoT), Modelagem Arquitetural (UML) e Testes de Carga.
- **Nicolas Mota de Almeida** — Engenharia de Requisitos, Modelagem de Software, Desenvolvimento Front-end e Apresentação.
- **Paulo Otávio Silva Pereira** — Arquitetura de Software, Desenvolvimento Mobile/Web, Infraestrutura em Nuvem (BaaS) e Integração com IA.
