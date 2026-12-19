label prologo_part_2:
    scene bg galpao

# Porque essa interação sequer acontece? ela não poderia acontecer dentro da construção? permitiria que a cena do carro se aprofundasse melhor no que fosse necessario
# E tornaria a cena do corredor util pra introduzir a bruna de verdade

    "Eliane e Rafaela descem do carro e se deparam com a fachada de um edificio velho rodeado por galpões cinzentos"
    "O concreto do prédio está marcado pela chuva e os galpões apresentam uma ferrugem que parece estar presente há anos."
    "Qualquer morador da metropole concluiria que o edificio está abandonado. Se não fosse é claro pela figura de uma mulher alta e forte encostada na porta do prédio."
    "A mulher, que estava prestes subir na própria moto, veste um uniforme do mesmo corte que Rafaela, tem pele cor de bronze e possui um sorriso enorme no rosto ao ver suas colegas de trabalho."

    "???" "Essa daí é a possuida? Vai levar ela pro abate?"
    e "ABATE?"
    r "Urgh, não, eu não vou levar ela pro abate, a gente nem tem esse procedimento na empresa"
    b "Hah, eu tô só querendo assustar a novata, mas e ai? Decidiu entrar pro time é? Meu nome é Bruna, e o seu? Novata."
    e "Ah, hah, Ufa... É Eliane... Eu entrei pro time, ou algo assim... Era isso ou eu tomava um tiro na cabeça..."
    b "Pff, mas você ja perdeu a cabeça naquele ritual! Perder duas vezes não faria mal, Hah!"
    e "Ser sequestrada foi assustador... Como vocês sequer me acharam?"
    b "Sabe, tava tendo relatos de desaparecimentos na região, nossa investigação chegou a conclusão de que esse casos tinham envolvimento ocultista"
    b "A Rafa teve que ficar o mês todo de ronda pra ver se os malucos iam fazer alguma parada, e acabou que agora você ta aqui!"
    r "Foi um saco..."
    b "Bom, galera, tô indo nessa já que bati meu ponto"
    e "Você vai embora? Achei que você ia com a gente"
    r "Ela é de outro departamento"
    b "Hah, poisé novata, não é todo dia que se pode ver o rostinho lindo de uma S.C.B."
    r "Ainda bem."
    b "Aí novata, a Rafa pode ser meio rabugenta as vezes, mas ela e o resto do pessoal do S.R.O. tem um coração grande, viu? Se cuidem! Boa sorte com a Diretora!"
    e "Obrigada"
    r "Se cuida"
    "Bruna parte dali fazendo um sinal de paz com os dedos, restando apenas Rafaela e Eliane na frente da construção."
    r "Vamos, você tem que assinar uma papelada"
    
    jump prologo_part_2_elevador

label prologo_part_2_elevador:
    scene bg elevador

    "Ambas entram no prédio, seguindo por um elevador que desce até o fundo da construção."
    "O elevador desce rangendo para o subsolo, onde fica a verdadeira localização do Setor de Resposta ao Ocultismo"
    e "Quem é a Diretora?"
    r "Nossa chefe, Diana, é a Diretora Executiva da S.T.M. A velha ta no cargo fazem 20 anos desde que o pai dela morreu. Antes ela trabalhava no Setor de Contenção."
    r "Ela ta aqui no departamento só pra te ver."
    e "Caramba eu... nem sei o que dizer..."
    e "Acho que tenho muitas siglas novas pra aprender dessa empresa, pensava que vocês só cuidavam do saneamento aqui do distrito"
    e "E eu achava que isso de ocultismo era só coisa de maluco que eles falavam na internet, isso é frequente o suficiente pra vocês terem um prédio cheio de gente pra isso?"
    r "A gente também faz saneamento básico. Mas é só trabalho de fachada, e a gente apaga a memória das pessoas que fica sabendo dos detalhes mais fundos."
    r "Inclusive sua memória seria apagada se a gente descobrisse que você entrou em contato com ocultismo pela internet"
    e "O que? Mas eu não tinha envolvimento com essa gente! Eu só via uns posts daquelas paginas de fofoca e fake news"
    r "Hm, é bom sempre garantir."
    "*Som de elevador*"
    "O elevador chega no unico andar do edificio, o Setor de Resposta ao Ocultismo aguarda Eliane e Rafaela para uma reunião com a Diretora Executiva."
    r "Já era hora."

    jump prologo_part_2_stm

label prologo_part_2_stm:
    "DEMO"

    scene bg corredor

    "As portas de ferro do elevador se abrem, revelando um corredor longo ornamentado com madeira de qualidade, constrastando com o cenário acabado da fachada do edificio"
    "É possivel ver diversos agentes da S.T.M. trajados com roupas comuns de escritorio, e com ferramentas especialidas para o combate ao ocultismo"

    e "Esse lugar parece... um escritorio comum? Bem parecido com o meu antigo emprego..."

# PRIORIDADE: Talvez essa interação com esse agente em especifico não precise acontecer, sinto que ela atrapalha mais do que ajuda
    ep "Só que além do cheiro de café, tem... cheiro de cloro?"

    "Um jovem agente carregando uma caixa com fitas de contenção amarela passa ao lado de Eilen e Rafaela"
    "O rapaz está sujo com sangue, mas aparenta ser sangue que ele estava realizando uma limpesa"

# aqui tem que acontecer uma interação entre o rapaz e a rafaela
# elas precisam terminar a interação e continuar andando até a porta da sala de reuniões
    "Agente" ""


# rafaela vai dar conselhos sobre como interagir com a chefe, eilen vai ficar nervosa mas vai entender
# ambas vão entrar na sala de reunião


    jump prologo_part_2_stm_reuniao

label prologo_part_2_stm_reuniao:

    scene bg reuniao

# descrição sobre a sala, e o fato da diana estar nela
# descrição da diana
# fala encerrando a descrição dela e descrevendo que ela vai interagir com a eilen agora

    d "Eliane. Correto?"
    e "Sim, esse é o meu nome, o seu é Diana?"
    d "Certo. Sei que tem uma certa introdução basica a nossa empresa e este setor."
    e "Mais ou menos, eu tipo, achava que a S.T.M. no geral trabalhava só com saneamento, daí descubro que também trabalham contra ocultistas, eu nem sabia que ocultistas existiam de verdade"
    d "Entendo. Você tem muito a aprender."
    e "E tipo, eu até preciso de emprego, mas é meio estranho que isso seja de maneira forçada"
    d "Você sabe do crime que cometeu?"
    e "Crime? Mas eu que fui vitima de um sequestro! Que crime eu cometi???"
    d "Entrar em contato e ser exposta ao ocultismo é considerado crime contra a metropole."
    e "Mas- Eu nem sabia disso"
    d "Ninguém sabe disso. Algumas leis são segredos metropolitanos."
    e "Oh..."
    d "Pela mesma lei, você deveria estar morta."
    e "..."
    d "A questão aqui é que a sua exposição é util pra essa empresa."
    e "Vocês não tavam querendo me matar agora pouco? Porque fala como se importasse comigo? Eu fui sequestrada e agora eu só sou um objeto corporativo"
    e "Eu nem sei porque eu quero ainda continuar viva, eu já não tenho nada mesmo, o que eu ganharia estando aqui?"
    d """
        Olha jovem, eu realmente odeio ter que te tratar assim. Mas pra essa empresa, você é uma ferramenta.
        E uma ferramenta pode sempre ser descartada quando perde seu uso. Você poderia ser substituida a qualquer segundo.
        Mas eu sei da situação que você vivia, sei que perdeu os pais muito cedo, e teve que viver por conta propria.
        Aceitar essa proposta é olhar pro seu passado e fazer o caminho ter valido a pena. Persistir é o que faz vingar o caminho que já foi dificil até então.
        Aqui você vai encontrar desafios, mas tenho certeza que você vai ficar de pé.
    """
    "O silencio ocupou a sala"
    e "*choro*"
    "..."

# em algum momento nessa interação toda elas tem que falar sobre os documentos
    
    e "Eu... tudo bem, eu acredito que vai ficar tudo bem, vou assinar os documentos pra entrar pra S.T.M."
    d "Tudo bem. Toma seu tempo."
    "Ao assinar "
    ep "Porque eu sinto como se ja tivesse ouvido alguns dos conselhos dela antes?"

