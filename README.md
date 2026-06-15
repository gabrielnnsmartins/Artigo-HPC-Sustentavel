# Computação de Alto Desempenho Sustentável

Repositório do artigo individual da disciplina de Infraestrutura de Hardware.

## Tema

Computação de Alto Desempenho Sustentável: eficiência energética, impacto ambiental e estratégias de otimização em ambientes HPC.

## Estrutura

```text
hpc-sustentavel/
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

## Como gerar o artigo

1. Criar um projeto no Overleaf usando o template SBC Conferences Template.
2. Substituir o arquivo principal pelo conteúdo de `artigo/artigo_hpc_sustentavel.tex`.
3. Enviar o arquivo `artigo/referencias.bib` para o projeto.
4. Compilar no Overleaf.
5. Baixar o PDF final e salvar em `artigo/artigo_hpc_sustentavel.pdf`.

## Dados

Os dados usados são públicos e foram organizados manualmente a partir das fontes listadas em `dados/fontes_consultadas.md`.

## Código

O script `codigo/gerar_graficos.py` gera gráficos simples a partir dos arquivos CSV da pasta `dados/`.
