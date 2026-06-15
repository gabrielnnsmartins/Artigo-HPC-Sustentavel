# Computação de Alto Desempenho Sustentável

Repositório referente ao artigo individual da disciplina de **Infraestrutura de Hardware**.

## Informações do trabalho

- **Tema:** Computação de Alto Desempenho Sustentável
- **Autor:** Gabriel Nunes Martins
- **Modalidade:** artigo individual sem submissão
- **Template do artigo:** SBC
- **Formato de citação:** IEEE
- **Tipo de pesquisa:** revisão bibliográfica exploratória com análise de dados públicos

## Objetivo

O objetivo deste trabalho é analisar como a Computação de Alto Desempenho pode reduzir seu impacto ambiental sem comprometer a capacidade de processamento necessária para aplicações científicas e industriais.

O artigo discute estratégias como eficiência energética de hardware, uso de aceleradores, otimização de software, escalonamento inteligente, resfriamento eficiente e uso de métricas como desempenho por watt e energia até a solução.

## Estrutura do repositório

```text
hpc-sustentavel/
├── README.md
├── artigo/
│   ├── artigo_hpc_sustentavel.tex
│   ├── referencias.bib
│   └── artigo_hpc_sustentavel.pdf
├── dados/
│   ├── consumo_datacenters.csv
│   ├── eficiencia_green500.csv
│   └── fontes_consultadas.md
├── codigo/
│   ├── gerar_graficos.py
│   └── README.md
└── figuras/
    ├── consumo_datacenters.png
    └── eficiencia_hpc.png
```

## Artigo

O arquivo principal do artigo está em:

```text
artigo/artigo_hpc_sustentavel.tex
```

As referências bibliográficas estão em:

```text
artigo/referencias.bib
```

O PDF final, após compilação no Overleaf, deve ser salvo em:

```text
artigo/artigo_hpc_sustentavel.pdf
```

## Dados utilizados

Os dados utilizados no trabalho estão na pasta `dados/`.

- `consumo_datacenters.csv`: dados resumidos sobre consumo energético de data centers.
- `eficiencia_green500.csv`: dados resumidos sobre eficiência energética em sistemas HPC.
- `fontes_consultadas.md`: lista das principais fontes usadas no artigo.

Os dados foram organizados manualmente a partir de fontes públicas, com o objetivo de apoiar a discussão teórica apresentada no artigo.

## Código de apoio

O script abaixo gera gráficos simples a partir dos arquivos CSV presentes na pasta `dados/`:

```text
codigo/gerar_graficos.py
```

Para executar:

```bash
python codigo/gerar_graficos.py
```

Caso as bibliotecas não estejam instaladas:

```bash
pip install pandas matplotlib
```

Após a execução, os gráficos serão salvos na pasta `figuras/`.

## Observação metodológica

Este trabalho não propõe uma implementação experimental própria de sistema HPC. A contribuição está na análise bibliográfica e técnica sobre sustentabilidade em Computação de Alto Desempenho, apoiada por dados públicos e por gráficos gerados a partir desses dados.
