# Checklist da cópia fora da rede

Imprima ou deixe junto do HD. Marque a cada vez.

## Uma vez só (montar)

- [ ] Liste o que faria falta se sumisse hoje: fotos, documentos, contratos, trabalho, senhas impressas.
- [ ] Tenha um HD externo (ou pendrive grande) só para isso. Não use o mesmo do backup automático.
- [ ] Ponha uma etiqueta no HD: "CÓPIA FORA DA REDE — não deixar ligado".
- [ ] Escolha o lugar de guardar: gaveta, armário, casa de alguém de confiança. Longe de calor e de umidade.
- [ ] Marque no calendário um lembrete todo mês (ou toda semana, se o trabalho muda muito).

## A cada cópia (10 minutos mais o tempo de copiar)

- [ ] Ligue o HD.
- [ ] Copie (com o `copia_gaveta.py copiar`, ou arrastando as pastas para uma pasta nova com a data).
- [ ] Confira se abre: o `copia_gaveta.py` confere sozinho; à mão, abra três arquivos ao acaso no HD.
- [ ] Ejete com segurança e **desconecte o cabo**.
- [ ] Guarde o HD de volta no lugar.
- [ ] Não apague a cópia anterior enquanto houver espaço: se um arquivo já estava estragado, a cópia velha salva.

## A cada seis meses

- [ ] Rode `copia_gaveta.py conferir` na cópia mais antiga que você guarda.
- [ ] Se puder, tenha uma segunda cópia em outro endereço (fogo e água não escolhem gaveta).

## O que esta cópia não faz

- Não protege de fogo, água, queda ou roubo do próprio HD. Por isso a segunda cópia em outro lugar.
- Não dura séculos. HD estraga com o tempo; por isso a conferência de tempos em tempos.
- Fora da rede ninguém apaga à distância, mas só enquanto o cabo estiver desligado. Ligado o dia todo, vira um backup comum.
