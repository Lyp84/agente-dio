# Fundamentos de Segurança da Informação

## Conceitos base

- **Vulnerabilidade:** fraqueza em um sistema que pode ser explorada por uma ameaça.
- **Ameaça:** agente ou evento capaz de explorar uma vulnerabilidade.
- **Risco:** probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto.
- **Controle:** medida aplicada para reduzir ou eliminar o risco.

## Tríade CIA

| Princípio | Definição | Exemplo de violação |
|---|---|---|
| Confidencialidade | Informação acessível apenas a autorizados | Vazamento de dados de usuários |
| Integridade | Dados não alterados de forma não autorizada | Modificação de registros financeiros |
| Disponibilidade | Sistemas acessíveis quando necessários | DDoS ou ransomware |

## Boas práticas

- Validar e sanitizar entradas do usuário
- Usar consultas parametrizadas em bancos de dados
- Aplicar o princípio do menor privilégio
- Manter sistemas e dependências atualizados
- Registrar e monitorar logs de autenticação e acesso
- Implementar MFA onde possível

## Classificação de vulnerabilidades

- **CWE:** taxonomia de fraquezas de software (ex.: CWE-89 para SQL Injection)
- **CVSS:** sistema de pontuação de severidade (0.0 a 10.0)
- **MITRE ATT&CK:** matriz de táticas e técnicas de ataque