<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Duster-X</title>

    <style>
.acoes-principais{display:flex !important;flex-direction:row !important;flex-wrap:nowrap !important;gap:10px;margin-top:10px;width:100%}
.acoes-principais button{flex:1 1 0 !important;width:50% !important;margin:0 !important;display:block !important}
.acoes-principais #falar,.acoes-principais #perguntar{margin:0}

:root{--bg:#212121;--panel:#171717;--panel2:#2f2f2f;--text:#ececec;--muted:#a9a9a9;--border:#3d3d3d;--accent:#10a37f}
*{box-sizing:border-box}html,body{margin:0;min-height:100%;font-family:Arial,Helvetica,sans-serif;background:var(--bg);color:var(--text)}
body{min-height:100vh;display:flex;flex-direction:column}
header{position:sticky;top:0;z-index:20;height:58px;display:flex;align-items:center;padding:0 18px;border-bottom:1px solid var(--border);background:rgba(33,33,33,.96);backdrop-filter:blur(10px)}
header h1{font-size:18px;margin:0;font-weight:700}header p{display:none}
.container{width:min(900px,100%);margin:0 auto;padding:28px 18px 150px;flex:1}
#resposta{white-space:pre-wrap;line-height:1.65;font-size:16px;min-height:160px;padding:24px 0;color:var(--text)}
#pergunta{width:100%;min-height:58px;max-height:180px;resize:vertical;border:1px solid var(--border);border-radius:16px;background:var(--panel2);color:var(--text);padding:17px 18px;font-size:16px;outline:none}
#pergunta:focus{border-color:#666}
button{border:0;border-radius:10px;padding:11px 15px;font-size:14px;font-weight:600;cursor:pointer;background:#3a3a3a;color:white;transition:.15s}
button:hover{background:#4a4a4a}button:disabled{opacity:.45;cursor:not-allowed}
#perguntar{background:var(--accent);margin-top:10px}#perguntar:hover{background:#0d8c6d}
#falar{margin:10px 0}
.foto-area{margin-top:18px;padding:16px;border:1px solid var(--border);border-radius:14px;background:var(--panel)}
.foto-area h3{margin:0 0 12px;font-size:15px}#imagemInput{display:none}
.botoes-foto{display:flex;flex-wrap:wrap;gap:8px}
#previewContainer{display:none;margin-top:14px;text-align:center;padding:12px;border:1px solid var(--border);border-radius:12px}
#previewImagem{max-width:100%;max-height:360px;border-radius:10px}.remover-foto{margin-top:10px;background:#5a3030}
#imagemGeradaContainer{display:none;margin-top:20px;padding:16px;border:1px solid var(--border);border-radius:14px;background:var(--panel)}
#imagemGerada{display:block;max-width:100%;max-height:600px;margin:auto;border-radius:10px}.baixar{margin-top:10px}
#falar{margin:10px 0}
.criador-btn{display:block;width:100%;margin-top:28px;padding:12px;background:#292929;border:1px solid var(--border)}
.criador-btn:hover{background:#363636}.painel,#loginCriador{display:none;margin-top:18px;padding:18px;border:1px solid var(--border);border-radius:14px;background:var(--panel)}
.painel h2,#loginCriador h2{margin-top:0}.painel-item{padding:12px;margin-bottom:10px;background:#242424;border:1px solid var(--border);border-radius:9px}
.status{font-weight:bold}.sucesso{color:#42d3a4}.erro{color:#ff7b7b}
#codigoCriador{width:100%;padding:13px;border:1px solid var(--border);border-radius:9px;background:#2b2b2b;color:white;font-size:16px;margin-bottom:10px}
.fechar{background:#6b3030}footer{padding:18px;text-align:center;color:#777;font-size:12px}
.chat-label{font-size:13px;font-weight:700;color:#aaa;margin-bottom:4px}
@media(max-width:600px){.acoes-principais{display:flex !important;flex-direction:row !important;flex-wrap:nowrap !important}.acoes-principais button{flex:1 1 0 !important;width:50% !important}.container{padding:20px 12px 140px}#resposta{font-size:15px}.botoes-foto button{flex:1 1 100%}}
</style>

<style id="botoes-lado-a-lado">
.acoes-principais {
  display: flex !important;
  flex-direction: row !important;
  flex-wrap: nowrap !important;
  align-items: stretch !important;
  gap: 10px !important;
  width: 100% !important;
  margin-top: 10px !important;
}
.acoes-principais #falar,
.acoes-principais #perguntar {
  display: block !important;
  flex: 1 1 50% !important;
  width: 50% !important;
  margin: 0 !important;
}
</style>

</head>

<body>

<header>
    <h1>duster-x</h1>
    <p>Faça sua pergunta ou envie uma foto</p>
</header>

<div class="container">

    <div class="chat-label">:) Duster-X</div>
    <div id="resposta">
        Olá! Eu sou o Duster-X. Faça uma pergunta ou envie uma foto para começar.
    </div>

    <textarea
        id="pergunta"
        placeholder="Digite sua pergunta ou diga o que quer fazer com a foto..."
    ></textarea>

    <button id="falar">🎤 Falar</button>

    <div class="foto-area">
        <h3>📷 Fotos e imagens</h3>

        <input
            type="file"
            id="imagemInput"
            accept="image/*"
            capture="environment"
        >

        <div class="botoes-foto">
            <button id="escolherFoto">📷 Enviar foto</button>
            <button id="analisarFoto">🔎 Analisar foto</button>
            <button id="criarImagem">🎨 Criar imagem</button>
            <button id="editarFoto">♻️ Recriar/editar foto</button>
        </div>

        <div id="previewContainer">
            <img id="previewImagem" alt="Pré-visualização da foto">
            <button id="removerFoto" class="remover-foto">🗑️ Remover foto</button>
        </div>
    </div>

    <button id="perguntar">Perguntar</button>

    <div id="imagemGeradaContainer">
        <h3>🖼️ Imagem gerada</h3>
        <img id="imagemGerada" alt="Imagem gerada pelo Duster-X">
        <button id="baixarImagem" class="baixar">⬇️ Baixar imagem</button>
    </div>

    <button id="abrirLogin" class="criador-btn">
        🔐 Acesso do Criador / Staff
    </button>

    <div id="loginCriador">
        <h2>🔐 Acesso administrativo</h2>

        <p>Entre com seu código de Criador ou Staff.</p>

        <input
            id="codigoCriador"
            type="password"
            placeholder="Código secreto"
            autocomplete="off"
        >

        <button id="entrarCriador">Entrar no modo criador</button>

        <button id="cancelarLogin" class="fechar">Cancelar</button>

        <div id="resultadoLogin"></div>
    </div>

    <div id="painelAdmin" class="painel">
        <h2>🛠️ Painel Administrativo</h2>

        <div class="painel-item">
            <strong>Usuário autenticado:</strong>
            <span class="status sucesso">Lucas Benjamin</span>
        </div>

        <div class="painel-item">
            <strong>Modo:</strong>
            Criador / Administrador
        </div>

        <div class="painel-item">
            <strong>Sistema:</strong>
            Duster-X
        </div>

        <div class="painel-item">
            <strong>Servidor:</strong>
            Cloudflare Worker
        </div>

        <div class="painel-item">
            <strong>IA:</strong>
            Gemini duster-x
        </div>

        <button id="fecharPainel">🚪 Sair do modo criador</button>
    </div>

</div>

<footer>
    Duster-X • Criado por Lucas Benjamin
</footer>

<script>
    const API_URL = "https://duster-x.lucasaasn.workers.dev";

    const perguntaInput = document.getElementById("pergunta");
    const respostaDiv = document.getElementById("resposta");
    const perguntarButton = document.getElementById("perguntar");
    const falarButton = document.getElementById("falar");

    const imagemInput = document.getElementById("imagemInput");
    const escolherFoto = document.getElementById("escolherFoto");
    const analisarFoto = document.getElementById("analisarFoto");
    const criarImagem = document.getElementById("criarImagem");
    const editarFoto = document.getElementById("editarFoto");
    const removerFoto = document.getElementById("removerFoto");

    const previewContainer = document.getElementById("previewContainer");
    const previewImagem = document.getElementById("previewImagem");

    const imagemGeradaContainer =
        document.getElementById("imagemGeradaContainer");
    const imagemGerada =
        document.getElementById("imagemGerada");
    const baixarImagem =
        document.getElementById("baixarImagem");

    const abrirLogin = document.getElementById("abrirLogin");
    const loginCriador = document.getElementById("loginCriador");
    const codigoCriador = document.getElementById("codigoCriador");
    const entrarCriador = document.getElementById("entrarCriador");
    const cancelarLogin = document.getElementById("cancelarLogin");
    const resultadoLogin = document.getElementById("resultadoLogin");
    const painelAdmin = document.getElementById("painelAdmin");
    const fecharPainel = document.getElementById("fecharPainel");

    let codigoAutenticado = null;
    let perfilAutenticado = null;
    let imagemBase64 = null;
    let imagemMimeType = "image/jpeg";

    function mostrarResposta(texto) {
        respostaDiv.textContent = texto || "A IA não retornou uma resposta.";
    }

    function limparImagemGerada() {
        imagemGeradaContainer.style.display = "none";
        imagemGerada.removeAttribute("src");
    }

    function limparFoto() {
        imagemBase64 = null;
        imagemMimeType = "image/jpeg";
        imagemInput.value = "";
        previewImagem.removeAttribute("src");
        previewContainer.style.display = "none";
    }

    function bloquearBotoes(valor) {
        perguntarButton.disabled = valor;
        analisarFoto.disabled = valor;
        criarImagem.disabled = valor;
        editarFoto.disabled = valor;
    }

    function obterCorpoBase(pergunta) {
        const corpo = { pergunta };

        if (imagemBase64) {
            corpo.imagem = imagemBase64;
            corpo.mimeType = imagemMimeType;
        }

        if (perfilAutenticado === "criador") corpo.codigoCriador = codigoAutenticado;
        if (perfilAutenticado === "staff") corpo.codigoStaff = codigoAutenticado;

        return corpo;
    }

    escolherFoto.addEventListener("click", () => {
        imagemInput.click();
    });

    imagemInput.addEventListener("change", () => {
        const arquivo = imagemInput.files?.[0];

        if (!arquivo) return;

        if (!arquivo.type.startsWith("image/")) {
            mostrarResposta("Escolha um arquivo de imagem.");
            limparFoto();
            return;
        }

        const leitor = new FileReader();

        leitor.onload = () => {
            const resultado = String(leitor.result || "");
            const separador = resultado.indexOf(",");

            if (separador === -1) {
                mostrarResposta("Não consegui ler a imagem.");
                return;
            }

            imagemMimeType = arquivo.type || "image/jpeg";
            imagemBase64 = resultado.substring(separador + 1);

            previewImagem.src = resultado;
            previewContainer.style.display = "block";

            mostrarResposta(
                "📷 Foto carregada.\n\n" +
                "Agora você pode analisar, criar uma imagem ou editar/recriar a foto."
            );
        };

        leitor.onerror = () => {
            mostrarResposta("Não consegui carregar a foto.");
            limparFoto();
        };

        leitor.readAsDataURL(arquivo);
    });

    removerFoto.addEventListener("click", () => {
        limparFoto();
        mostrarResposta("Foto removida.");
    });

    async function enviarPergunta() {
        const pergunta = perguntaInput.value.trim();

        if (!pergunta) {
            mostrarResposta("Digite uma pergunta primeiro.");
            return;
        }

        bloquearBotoes(true);
        mostrarResposta("Pensando...");

        try {
            const response = await fetch(API_URL, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(obterCorpoBase(pergunta))
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.erro || "Erro ao conectar com o servidor."
                );
            }

            mostrarResposta(data.resposta);
        } catch (erro) {
            console.error(erro);
            mostrarResposta(
                "Não consegui conectar com a IA.\n\nErro: " +
                erro.message
            );
        } finally {
            bloquearBotoes(false);
        }
    }

    perguntarButton.addEventListener("click", enviarPergunta);

    perguntaInput.addEventListener("keydown", function(event) {
        if (event.key === "Enter" && !event.shiftKey) {
            event.preventDefault();
            enviarPergunta();
        }
    });

    async function analisarFotoFunc() {
        if (!imagemBase64) {
            mostrarResposta("Envie uma foto primeiro.");
            imagemInput.click();
            return;
        }

        const pergunta =
            perguntaInput.value.trim() ||
            "Analise esta imagem cuidadosamente e explique o que aparece nela.";

        bloquearBotoes(true);
        mostrarResposta("🔎 Analisando a foto...");

        try {
            const response = await fetch(API_URL, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    ...obterCorpoBase(pergunta),
                    pergunta
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.erro || "Erro ao analisar a imagem."
                );
            }

            mostrarResposta(data.resposta);
        } catch (erro) {
            console.error(erro);
            mostrarResposta(
                "Não consegui analisar a foto.\n\nErro: " +
                erro.message
            );
        } finally {
            bloquearBotoes(false);
        }
    }

    analisarFoto.addEventListener("click", analisarFotoFunc);

    async function gerarImagem(acao, textoPadrao) {
        const pergunta =
            perguntaInput.value.trim() || textoPadrao;

        if (!pergunta) {
            mostrarResposta(
                "Escreva o que você quer criar ou alterar."
            );
            perguntaInput.focus();
            return;
        }

        if (acao === "recriar_foto" && !imagemBase64) {
            mostrarResposta(
                "Para recriar/editar uma foto, envie uma foto primeiro."
            );
            imagemInput.click();
            return;
        }

        bloquearBotoes(true);
        limparImagemGerada();
        mostrarResposta("🎨 Criando sua imagem...");

        try {
            const corpo = {
                acao,
                pergunta,
                codigoCriador: perfilAutenticado === "criador" ? codigoAutenticado : "",
                codigoStaff: perfilAutenticado === "staff" ? codigoAutenticado : ""
            };

            if (imagemBase64) {
                corpo.imagem = imagemBase64;
                corpo.mimeType = imagemMimeType;
            }

            const response = await fetch(API_URL, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(corpo)
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.erro || "Erro ao gerar a imagem."
                );
            }

            if (
                data.tipo !== "imagem" ||
                !data.imagem
            ) {
                throw new Error(
                    "A Gemini não retornou uma imagem válida."
                );
            }

            const mime = data.mimeType || "image/png";
            imagemGerada.src =
                "data:" + mime + ";base64," + data.imagem;

            imagemGeradaContainer.style.display = "block";

            mostrarResposta(
                "✅ Imagem criada com sucesso!"
            );

            imagemGeradaContainer.scrollIntoView({
                behavior: "smooth",
                block: "center"
            });
        } catch (erro) {
            console.error(erro);
            mostrarResposta(
                "Não consegui criar a imagem.\n\nErro: " +
                erro.message
            );
        } finally {
            bloquearBotoes(false);
        }
    }

    criarImagem.addEventListener("click", () => {
        gerarImagem(
            "gerar_imagem",
            "Crie uma imagem conforme a descrição."
        );
    });

    editarFoto.addEventListener("click", () => {
        gerarImagem(
            "recriar_foto",
            "Recrie ou edite esta foto mantendo os elementos principais."
        );
    });

    baixarImagem.addEventListener("click", () => {
        if (!imagemGerada.src) return;

        const link = document.createElement("a");
        link.href = imagemGerada.src;
        link.download = "duster-x-imagem.png";
        document.body.appendChild(link);
        link.click();
        link.remove();
    });

    abrirLogin.addEventListener("click", function() {
        loginCriador.style.display = "block";
        painelAdmin.style.display = "none";
        resultadoLogin.textContent = "";
        codigoCriador.value = "";
        codigoCriador.focus();
    });

    cancelarLogin.addEventListener("click", function() {
        loginCriador.style.display = "none";
        codigoCriador.value = "";
        resultadoLogin.textContent = "";
    });

    entrarCriador.addEventListener("click", async function() {
        const codigo = codigoCriador.value.trim();

        if (!codigo) {
            resultadoLogin.innerHTML =
                '<p class="erro">Digite o código secreto.</p>';
            return;
        }

        entrarCriador.disabled = true;
        resultadoLogin.innerHTML = "<p>Verificando...</p>";

        try {
            const response = await fetch(API_URL, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    acao: "autenticar",
                    codigo
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.erro || "Erro na autenticação."
                );
            }

            if (data.autenticado === true && ["criador", "staff"].includes(data.perfil)) {
                codigoAutenticado = codigo;
                perfilAutenticado = data.perfil;
                loginCriador.style.display = "none";
                painelAdmin.style.display = "block";
                const ehCriador = perfilAutenticado === "criador";
                painelAdmin.querySelector("h2").textContent = ehCriador ? "🛠️ Painel do Criador" : "🛡️ Painel STAFF";
                painelAdmin.querySelector(".painel-item .status").textContent = ehCriador ? "Lucas Benjamin" : "joao";
                painelAdmin.querySelectorAll(".painel-item")[1].innerHTML = "<strong>Modo:</strong> " + (ehCriador ? "Criador / Administrador" : "joaoP2 / Moderador");
                resultadoLogin.innerHTML = '<p class="sucesso">Autenticação realizada.</p>';
                mostrarResposta(ehCriador ? "🔐 Modo Criador ativado.\n\nOlá, Lucas Benjamin!" : "🛡️ Acesso STAFF ativado.");
            } else {
                codigoAutenticado = null;
                perfilAutenticado = null;

                resultadoLogin.innerHTML =
                    '<p class="erro">Código incorreto.</p>';
            }
        } catch (erro) {
            console.error(erro);
            codigoAutenticado = null;
            perfilAutenticado = null;

            resultadoLogin.innerHTML =
                '<p class="erro">' +
                "Não foi possível verificar o código.<br><br>" +
                erro.message +
                "</p>";
        } finally {
            entrarCriador.disabled = false;
        }
    });

    fecharPainel.addEventListener("click", function() {
        codigoAutenticado = null;
        perfilAutenticado = null;
        painelAdmin.style.display = "none";
        mostrarResposta("🔓 Modo Criador encerrado.");
        codigoCriador.value = "";
    });

    const SpeechRecognition =
        window.SpeechRecognition ||
        window.webkitSpeechRecognition;

    if (SpeechRecognition) {
        const recognition = new SpeechRecognition();

        recognition.lang = "pt-BR";
        recognition.continuous = false;
        recognition.interimResults = false;

        falarButton.addEventListener("click", function() {
            recognition.start();
        });

        recognition.onstart = function() {
            falarButton.textContent = "🎤 Ouvindo...";
            falarButton.disabled = true;
        };

        recognition.onresult = function(event) {
            const texto =
                event.results[0][0].transcript;

            perguntaInput.value = texto;
        };

        recognition.onend = function() {
            falarButton.textContent = "🎤 Falar";
            falarButton.disabled = false;
        };

        recognition.onerror = function() {
            falarButton.textContent = "🎤 Falar";
            falarButton.disabled = false;
        };
    } else {
        falarButton.disabled = true;
        falarButton.textContent =
            "🎤 Voz não suportada neste navegador";
    }
</script>

</body>
</html>
