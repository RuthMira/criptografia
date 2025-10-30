# 🔐 RSA Modular - Criptografia Assimétrica com Arquivos Separados

Este exemplo segue o modelo original do professor, mas com **arquivos separados** para cada etapa do processo de criptografia RSA.

---

## 📂 Estrutura
```
py3/
├── gerar_chaves.py        → Gera o par de chaves RSA
├── criptografar.py        → Criptografa a mensagem com a chave pública
├── descriptografar.py     → Descriptografa com a chave privada
```

---

## ⚙️ Execução passo a passo

### 1️⃣ Gerar as chaves
```bash
python3 py3/gerar_chaves.py
```
**Saída esperada:**
```
✅ Par de chaves RSA gerado com sucesso:
   - chave_privada.pem
   - chave_publica.pem
```

---

### 2️⃣ Criptografar uma mensagem
```bash
python3 py3/criptografar.py
```
O script pedirá que você digite uma mensagem.  
Ele usará `chave_publica.pem` para cifrar e criará o arquivo `mensagem_cifrada.txt`.

**Exemplo de saída:**
```
Digite a mensagem para criptografar: Mensagem secreta da Ruth
🔒 Mensagem criptografada com sucesso!
   - Arquivo gerado: mensagem_cifrada.txt
   - Visualização base64:
     LxkA3h2Ld8HyE... (texto cifrado)
```

---

### 3️⃣ Descriptografar a mensagem
```bash
python3 py3/descriptografar.py
```
Ele usará `chave_privada.pem` para abrir a mensagem cifrada e mostrar o texto original.

**Exemplo de saída:**
```
🔓 Mensagem descriptografada com sucesso!
   Conteúdo original: Mensagem secreta da Ruth
```

---

## 🧠 Explicação Técnica

| Etapa | Função | Descrição |
|-------|--------|-----------|
| Geração | `rsa.generate_private_key()` | Cria uma chave privada de 2048 bits e sua chave pública correspondente. |
| Criptografia | `public_key.encrypt()` | Usa OAEP com SHA-256 para cifrar a mensagem. |
| Descriptografia | `private_key.decrypt()` | Recupera a mensagem original usando a chave privada. |

---

## ✅ Resultados Obtidos
- Arquivos `.pem` gerados corretamente;
- Mensagem cifrada salva como binário (`mensagem_cifrada.txt`);
- Recuperação bem-sucedida do texto original ao descriptografar.

---

## 📚 Conclusão
Este modelo modular facilita a compreensão de cada parte do processo de criptografia RSA,
mostrando claramente a relação entre **chave pública (criptografia)** e **chave privada (descriptografia)**.
