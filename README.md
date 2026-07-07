# Ollama Flask LLM Interface

Bu proje, yerel Ollama CLI kullanarak bir web arayüzünden LLM sorgusu yapmanızı sağlar.

## Gereksinimler

- Python 3
- Ollama CLI (`ollama`)
- `qwen2.5-coder:3b` modelinin Ollama'da yüklü olması

## Kurulum

1. `requirements.txt` içindeki paketleri yükleyin:

```bash
python3 -m pip install -r requirements.txt
```

2. `ollama` yüklü değilse yükleyin veya sistemde `ollama` komutunun erişilebilir olduğundan emin olun.

3. Modelinizi Ollama ile yükleyin:

```bash
ollama pull qwen2.5-coder:3b
```

## Çalıştırma

Sanal ortamı oluşturup bağımlılıkları yüklediyseniz, uygulamayı şu şekilde başlatın:

```bash
cd /home/ubuntu/VBL1
source .venv/bin/activate
python llm.py
```

Veya doğrudan venv Python ile:

```bash
cd /home/ubuntu/VBL1
./.venv/bin/python llm.py
```

Eğer `run.sh` çalıştırma izni verilmişse, şu şekilde de başlatabilirsiniz:

```bash
cd /home/ubuntu/VBL1
./run.sh
```

Sonra tarayıcıda `http://localhost:5000` adresine gidin.

## Notlar

- Web arayüzünde model seçimi mevcut, ancak proje varsayılan olarak `qwen2.5-coder:3b` modelini kullanır.
- `Flask` yüklü olmadığı için `requirements.txt` eklendi.
