# Artigos do blog — cada um: slug, título, categoria, data, resumo, corpo (HTML), referências
POSTS=[
dict(
slug='tratamento-clinico-endometriose',
title='Tratamento clínico da endometriose: quais são as opções hormonais?',
cat='Endometriose', date='2026-12-15',
desc='Muitas mulheres com endometriose controlam a dor com medicamentos. Conheça as opções hormonais, como elas agem e quais são os efeitos mais comuns.',
body='''
<p class="lead">Quando recebem o diagnóstico de endometriose, muitas mulheres imaginam que a cirurgia será inevitável. Na prática, boa parte delas controla bem os sintomas com medicamentos. Conhecer as opções ajuda a decidir, junto com o seu médico, o tratamento mais adequado para o seu caso.</p>
<h2>O que o tratamento clínico pode fazer</h2>
<p>A endometriose é uma doença inflamatória e crônica, em que um tecido parecido com o endométrio (o revestimento interno do útero) cresce fora do útero. Esse tecido responde aos hormônios do ciclo menstrual, principalmente ao estrogênio. Por isso, a maior parte dos tratamentos age reduzindo o estímulo hormonal e, muitas vezes, interrompendo a menstruação.</p>
<p>O objetivo é controlar a dor e melhorar a qualidade de vida. Os medicamentos não eliminam as lesões, por isso o tratamento geralmente é de longo prazo. A diretriz da Sociedade Europeia de Reprodução Humana e Embriologia (ESHRE, 2022) reconhece que o tratamento hormonal pode ser iniciado com base nos sintomas e nos exames de imagem, sem uma cirurgia para confirmar o diagnóstico.</p>
<h2>As opções de primeira linha</h2>
<p>Para a maioria das mulheres que não estão tentando engravidar, o tratamento começa por medicamentos com boa experiência de uso:</p>
<ul>
<li><strong>Progestagênios:</strong> hormônios semelhantes à progesterona, como o dienogeste e o desogestrel, usados por via oral. Uma revisão Cochrane de 2025, que reuniu 33 estudos, concluiu que eles provavelmente reduzem a dor e a cólica menstrual em comparação com placebo. Os efeitos mais comuns são pequenos sangramentos irregulares, alterações de humor e, em algumas mulheres, ganho de peso.</li>
<li><strong>Pílula anticoncepcional combinada:</strong> com estrogênio e progestagênio, pode ser usada de forma contínua, sem pausa, para evitar a menstruação. Nos estudos que compararam as duas opções, o alívio da dor foi semelhante ao dos progestagênios. Ela não é indicada para mulheres com alguns fatores de risco, como enxaqueca com aura, tabagismo após os 35 anos ou histórico de trombose.</li>
<li><strong>DIU hormonal com levonorgestrel e implante de etonogestrel:</strong> liberam progestagênio de forma contínua e também podem ajudar no controle da dor, sem depender do uso diário.</li>
</ul>
<p>Analgésicos e anti-inflamatórios podem ser associados nas crises de dor. A escolha leva em conta os sintomas, os efeitos colaterais, a necessidade de contracepção e as preferências de cada mulher.</p>
<h2>Quando a primeira opção não funciona</h2>
<p>Se a dor não melhora o suficiente ou os efeitos colaterais incomodam, é possível trocar de medicamento. Quando a primeira linha não resolve, a diretriz da ESHRE indica opções que bloqueiam de forma mais intensa a produção de hormônios pelos ovários:</p>
<ul>
<li><strong>Agonistas de GnRH:</strong> injeções mensais ou trimestrais que induzem um estado semelhante à menopausa. Funcionam bem, mas provocam ondas de calor, secura vaginal e perda de massa óssea. Por isso, costumam ser usados por tempo limitado e associados a uma pequena dose de hormônios, chamada de terapia <em>add-back</em>, que reduz esses efeitos.</li>
<li><strong>Antagonistas de GnRH orais:</strong> uma classe mais recente, em comprimidos. A relugolix, combinada a doses baixas de estradiol e noretisterona, foi testada em dois grandes estudos publicados na revista The Lancet em 2022: cerca de três em cada quatro mulheres tiveram melhora importante da cólica, contra cerca de três em cada dez no grupo placebo, com pequena variação da densidade óssea. Esses medicamentos já foram aprovados em outros países, como nos Estados Unidos e na Europa.</li>
</ul>
<p>Quando os medicamentos não controlam os sintomas, ou em situações específicas, a cirurgia pode ser indicada. Essa decisão também é individual.</p>
<h2>Medicamentos e gravidez</h2>
<p>A maioria dos tratamentos hormonais impede a ovulação. Eles controlam a dor, mas não aumentam a fertilidade e precisam ser suspensos quando a mulher decide tentar engravidar. Se esse é o seu plano, converse com seu médico para organizar a transição. Saiba mais no artigo sobre <a href="../blog/endometriose-e-fertilidade.html">endometriose e fertilidade</a>.</p>
<div class="callout"><strong>Quando procurar avaliação</strong><p>Procure seu ginecologista se a dor continua atrapalhando sua rotina apesar do tratamento, se os efeitos colaterais estão difíceis de tolerar ou se você pensa em engravidar. Não interrompa nem troque o medicamento por conta própria. Dor pélvica súbita e muito intensa, febre ou vômitos persistentes devem ser avaliados em um pronto-atendimento.</p></div>
''',
refs=[('Becker CM et al. ESHRE guideline: endometriosis. Hum Reprod Open. 2022','https://doi.org/10.1093/hropen/hoac009'),
      ('Chen I et al. Progestagens for pain symptoms associated with endometriosis. Cochrane Database Syst Rev. 2025','https://doi.org/10.1002/14651858.CD002122.pub3'),
      ('Alonso A et al. Medical management of endometriosis. Curr Opin Obstet Gynecol. 2024','https://doi.org/10.1097/GCO.0000000000000983'),
      ('Giudice LC et al. Once daily oral relugolix combination therapy versus placebo in patients with endometriosis-associated pain (SPIRIT 1 and 2). Lancet. 2022','https://doi.org/10.1016/S0140-6736(22)00622-5')],
related=['endometriose-e-fertilidade','endometriose-profunda-diagnostico']
),
dict(
slug='adenomiose-sintomas-e-tratamento',
title='Adenomiose: o que é, quais são os sintomas e como é o tratamento',
cat='Ginecologia', date='2026-12-08',
desc='Menstruação muito volumosa e cólica intensa podem ser sinais de adenomiose. Entenda o que é a doença, como é feito o diagnóstico e quais são os tratamentos.',
body='''
<p class="lead">Muitas mulheres só ouvem falar de adenomiose quando a palavra aparece no laudo de um ultrassom. Trata-se de uma condição benigna do útero, bastante comum, que pode não causar nenhum sintoma ou, ao contrário, provocar menstruações muito volumosas e cólicas intensas. A boa notícia é que hoje ela pode ser identificada por exames de imagem e há diferentes opções de tratamento.</p>
<h2>O que é a adenomiose</h2>
<p>O útero tem duas camadas principais: o endométrio, que reveste a parte de dentro e descama na menstruação, e o miométrio, a parede muscular. Na adenomiose, um tecido semelhante ao endométrio cresce dentro do miométrio. Esse tecido responde aos hormônios do ciclo, provoca inflamação e pode deixar o útero aumentado e mais sensível.</p>
<p>A adenomiose pode ser <strong>difusa</strong>, espalhada por boa parte da parede do útero, ou <strong>focal</strong>, concentrada em uma área. Quando forma um nódulo bem delimitado, recebe o nome de adenomioma.</p>
<p>Ela é parente próxima da endometriose, em que esse tecido cresce fora do útero, e as duas aparecem juntas com frequência. Também é comum encontrar adenomiose e miomas no mesmo útero. As causas ainda não são totalmente conhecidas.</p>
<h2>É uma doença comum?</h2>
<p>Durante muito tempo, a adenomiose só era diagnosticada depois da retirada do útero, ao microscópio. Por isso, sabe-se pouco sobre sua frequência na população em geral. Com a melhora dos exames de imagem, ela passou a ser identificada mais cedo, inclusive em mulheres jovens. Em um estudo britânico com quase mil mulheres atendidas em um ambulatório de ginecologia, o ultrassom transvaginal encontrou sinais de adenomiose em cerca de 1 em cada 5. A frequência foi maior com o aumento da idade, em quem já tinha engravidado e em quem tinha endometriose.</p>
<h2>Quais são os sintomas</h2>
<p>Parte das mulheres não tem sintomas e descobre a adenomiose por acaso. Quando existem, os mais frequentes são:</p>
<ul>
<li><strong>Sangramento menstrual aumentado:</strong> menstruações volumosas, com coágulos ou mais longas, que podem levar à anemia (falta de ferro no sangue), com cansaço, fraqueza e falta de ar.</li>
<li><strong>Cólica menstrual intensa:</strong> muitas vezes piora ao longo dos anos.</li>
<li><strong>Dor na relação sexual</strong> e <strong>dor pélvica</strong> também fora da menstruação.</li>
<li><strong>Dificuldade para engravidar</strong> ou abortos de repetição, em alguns casos.</li>
</ul>
<p>Esses sintomas não são exclusivos da adenomiose: miomas, pólipos e a endometriose podem causar queixas parecidas, por isso a avaliação completa é importante.</p>
<h2>Como é feito o diagnóstico</h2>
<p>Hoje o diagnóstico é feito principalmente por exames de imagem, sem necessidade de cirurgia. O <strong>ultrassom transvaginal</strong> é o exame inicial e, feito por um examinador experiente, identifica bem as alterações típicas da doença.</p>
<p>A <strong>ressonância magnética</strong> da pelve é uma alternativa ou complemento, útil quando o ultrassom deixa dúvidas ou quando é preciso planejar uma cirurgia. Nas mulheres com sangramento volumoso, também vale pedir um hemograma para verificar se há anemia.</p>
<h2>Quais são as opções de tratamento</h2>
<p>O tratamento depende dos sintomas, da idade, do desejo de engravidar e da presença de outras condições, como endometriose e miomas. A diretriz da Sociedade de Obstetras e Ginecologistas do Canadá (SOGC, 2023) descreve as principais opções:</p>
<ul>
<li><strong>Medicamentos para os sintomas:</strong> anti-inflamatórios para a cólica e ácido tranexâmico para reduzir o sangramento. Ajudam nos quadros mais leves, mas não tratam a doença em si.</li>
<li><strong>Tratamentos hormonais:</strong> são a primeira linha na maioria dos casos. O DIU hormonal com levonorgestrel costuma reduzir o sangramento e a dor e pode diminuir o volume do útero. Outros progestagênios, como o dienogeste, e as pílulas anticoncepcionais combinadas também são opções. Os análogos de GnRH (medicamentos que bloqueiam temporariamente a produção de hormônios pelos ovários) são eficazes, mas provocam sintomas de menopausa e são usados por períodos limitados.</li>
<li><strong>Embolização das artérias uterinas:</strong> procedimento feito por radiologia intervencionista, que reduz o fluxo de sangue para o útero. Pode ser considerada em casos selecionados.</li>
<li><strong>Cirurgia conservadora:</strong> a retirada das áreas de adenomiose preservando o útero pode ser indicada em situações específicas, principalmente na doença focal. É uma cirurgia complexa, e há risco de enfraquecer a parede do útero, o que exige cuidado em uma gravidez futura.</li>
<li><strong>Histerectomia (retirada do útero):</strong> é o único tratamento definitivo, reservado a mulheres que não desejam mais engravidar e não tiveram boa resposta às outras opções. Na maioria dos casos, pode ser feita por técnicas minimamente invasivas, como a laparoscopia ou a cirurgia robótica.</li>
</ul>
<p>Algumas técnicas mais recentes para tratar a adenomiose preservando o útero ainda estão em fase de estudo e validação.</p>
<h2>Adenomiose e gravidez</h2>
<p>A adenomiose pode reduzir as chances de gravidez em algumas mulheres. Uma análise de nove estudos mostrou que, na fertilização in vitro, mulheres com adenomiose tiveram menos chance de engravidar e risco maior de aborto do que mulheres sem a doença. Os estudos são bastante diferentes entre si, e o impacto varia de caso para caso. Muitas mulheres com adenomiose engravidam normalmente. Para quem deseja ter filhos, o ideal é planejar o tratamento com seu ginecologista e, quando indicado, com um especialista em reprodução humana.</p>
<div class="callout"><strong>Quando procurar avaliação</strong><p>Procure seu ginecologista se a menstruação exige trocar o absorvente a cada uma ou duas horas, traz coágulos grandes ou dura mais de sete dias, se a cólica atrapalha sua rotina ou se você sente cansaço e falta de ar sem motivo aparente. Sangramento muito intenso com tontura, desmaio ou palpitações deve ser avaliado em um pronto-atendimento.</p></div>
''',
refs=[('Dason ES et al. Guideline No. 437: Diagnosis and Management of Adenomyosis. J Obstet Gynaecol Can. 2023','https://doi.org/10.1016/j.jogc.2023.04.008'),
      ('Naftalin J et al. How common is adenomyosis? A prospective study of prevalence using transvaginal ultrasound in a gynaecology clinic. Hum Reprod. 2012','https://doi.org/10.1093/humrep/des332'),
      ('Etrusco A et al. Current Medical Therapy for Adenomyosis: From Bench to Bedside. Drugs. 2023','https://doi.org/10.1007/s40265-023-01957-7'),
      ('Shats M et al. Updates on adenomyosis and fertility. Curr Opin Obstet Gynecol. 2025','https://doi.org/10.1097/GCO.0000000000001039'),
      ('Vercellini P et al. Uterine adenomyosis and in vitro fertilization outcome: a systematic review and meta-analysis. Hum Reprod. 2014','https://doi.org/10.1093/humrep/deu041')],
related=['colica-menstrual-forte-e-normal','endometriose-e-fertilidade']
),
dict(
slug='endometriose-e-fertilidade',
title='Endometriose e fertilidade: é possível engravidar?',
cat='Endometriose', date='2026-12-01',
desc='Ter endometriose não significa que você não poderá engravidar. Entenda como a doença afeta a fertilidade e quais caminhos existem para quem deseja ter filhos.',
body='''
<p class="lead">Receber o diagnóstico de endometriose costuma trazer uma pergunta logo em seguida: “vou conseguir engravidar?”. A resposta, para muitas mulheres, é sim. A endometriose pode dificultar a gravidez, mas não é sinônimo de infertilidade, e hoje existem diferentes caminhos para quem deseja ter filhos. O mais importante é planejar com antecedência e com informação de qualidade.</p>
<h2>Qual é a relação entre endometriose e fertilidade?</h2>
<p>A endometriose é uma doença inflamatória em que um tecido parecido com o endométrio (o revestimento interno do útero) cresce fora do útero. Ela é mais frequente entre as mulheres com dificuldade para engravidar: segundo a diretriz da Sociedade Europeia de Reprodução Humana e Embriologia (ESHRE, 2022), a doença pode estar presente em até metade das mulheres com infertilidade.</p>
<p>Isso não quer dizer que toda mulher com endometriose terá dificuldade. Muitas engravidam naturalmente, inclusive algumas que só descobrem a doença depois. O impacto varia de pessoa para pessoa e depende, entre outros fatores, da extensão da doença, da idade e da reserva ovariana.</p>
<h2>Por que a endometriose pode dificultar a gravidez</h2>
<p>Ainda não se conhecem todos os mecanismos, mas os estudos apontam alguns caminhos pelos quais a doença pode interferir:</p>
<ul>
<li><strong>Inflamação na pelve:</strong> o ambiente inflamatório pode prejudicar o encontro entre o óvulo e o espermatozoide e o desenvolvimento inicial do embrião.</li>
<li><strong>Aderências e alterações da anatomia:</strong> a doença pode “colar” órgãos entre si e comprometer as trompas, que levam o óvulo até o útero.</li>
<li><strong>Endometriomas:</strong> são cistos de endometriose no ovário, que podem afetar a reserva ovariana, ou seja, a quantidade de óvulos disponíveis.</li>
<li><strong>Receptividade do útero:</strong> há indícios de que o endométrio de algumas mulheres com endometriose seja menos favorável à implantação do embrião.</li>
</ul>
<h2>O que precisa ser avaliado</h2>
<p>Para quem deseja engravidar, a avaliação vai além de confirmar a endometriose. Os pontos mais importantes são:</p>
<ul>
<li><strong>Idade:</strong> a fertilidade feminina diminui com o passar dos anos, com ou sem endometriose, e isso pesa muito na escolha do tratamento.</li>
<li><strong>Reserva ovariana:</strong> avaliada pela dosagem do hormônio antimülleriano (HAM) no sangue e pela contagem de folículos antrais (pequenas bolsas com óvulos visíveis no ultrassom).</li>
<li><strong>Mapeamento da doença:</strong> o ultrassom transvaginal com preparo intestinal ou a ressonância magnética mostram onde estão as lesões, se há endometriomas e se as trompas podem estar comprometidas.</li>
<li><strong>O casal:</strong> o espermograma do parceiro faz parte da investigação, porque outros fatores também influenciam a chance de gravidez.</li>
<li><strong>Os sintomas e os planos:</strong> a intensidade da dor e o tempo que o casal pode esperar também orientam a decisão.</li>
</ul>
<h2>Quais são os caminhos possíveis</h2>
<p>Não existe um tratamento único que sirva para todas. A diretriz da ESHRE descreve algumas opções, que são combinadas conforme cada caso:</p>
<ul>
<li><strong>Tentar engravidar naturalmente:</strong> pode ser uma opção para mulheres mais jovens, com boa reserva ovariana, trompas preservadas e doença menos extensa, com acompanhamento e prazo definido.</li>
<li><strong>Cirurgia por videolaparoscopia:</strong> nas formas iniciais da doença, a retirada das lesões pode aumentar as chances de gravidez natural. Nas formas profundas e nos endometriomas, o benefício para a fertilidade é menos claro, e a indicação costuma levar em conta principalmente a dor.</li>
<li><strong>Inseminação intrauterina com estímulo ovariano:</strong> pode ser considerada nas formas iniciais, quando as trompas estão pérvias (abertas).</li>
<li><strong>Fertilização in vitro (FIV):</strong> costuma ser indicada quando as trompas estão comprometidas, quando há fator masculino, quando outras tentativas não deram certo ou quando o prognóstico após a cirurgia é desfavorável. A diretriz considera a FIV segura para mulheres com endometriose, sem aumento da recorrência da doença.</li>
</ul>
<p>Depois de uma cirurgia, existe um índice chamado Índice de Fertilidade na Endometriose (EFI), calculado com base nos achados da operação, que ajuda a estimar a chance de gravidez natural e a decidir se vale a pena tentar sem tratamento ou partir para a reprodução assistida.</p>
<p>Um ponto que surpreende muitas pacientes: os remédios hormonais usados para controlar a dor, como pílulas e progestagênios, não aumentam a fertilidade. Eles são importantes para o controle dos sintomas, mas a diretriz não recomenda usá-los com o único objetivo de melhorar as chances de gravidez, já que impedem a ovulação enquanto estão em uso.</p>
<h2>Operar antes de tentar engravidar?</h2>
<p>Essa é uma das decisões mais delicadas. A cirurgia pode aliviar a dor e, em alguns casos, melhorar as chances de gravidez natural. Por outro lado, a retirada de endometriomas pode reduzir a reserva ovariana: uma revisão de estudos mostrou queda significativa do hormônio antimülleriano após esse tipo de cirurgia, que persistiu por até um ano e meio.</p>
<p>Por isso, a diretriz da ESHRE não recomenda operar endometriomas de rotina antes da fertilização in vitro apenas para aumentar a chance de ter um bebê. A cirurgia pode ser considerada quando há dor importante, quando o cisto dificulta o acesso aos óvulos ou quando há dúvida no diagnóstico. Nas formas profundas, a decisão também deve se basear principalmente nos sintomas e nas preferências da paciente.</p>
<p>Nos casos de endometriose extensa nos ovários, vale conversar sobre a preservação da fertilidade, como o congelamento de óvulos. A diretriz recomenda discutir os prós e contras dessa possibilidade, reconhecendo que o real benefício para mulheres com endometriose ainda não está estabelecido.</p>
<h2>E durante a gravidez?</h2>
<p>A gravidez não é um tratamento para a endometriose. Os sintomas podem melhorar durante a gestação, mas nem sempre isso acontece, e a doença pode voltar depois. Por isso, a diretriz orienta que nenhuma mulher seja aconselhada a engravidar com o objetivo de tratar a endometriose.</p>
<p>Alguns estudos mostram um risco maior de certas complicações, como aborto no primeiro trimestre, placenta prévia (placenta localizada sobre o colo do útero) e parto prematuro, sobretudo nas formas mais graves da doença. Ainda assim, essas complicações são pouco frequentes, e a diretriz considera que elas não justificam desencorajar a gravidez. O mais importante é que a equipe do pré-natal conheça o seu histórico.</p>
<div class="callout"><strong>Quando procurar avaliação</strong><p>Se você tem endometriose ou sintomas sugestivos e pensa em engravidar, converse com seu ginecologista antes mesmo de começar a tentar. De modo geral, também é indicado investigar quando a gravidez não acontece após 12 meses de tentativas, ou após 6 meses se você tiver 35 anos ou mais. Cada caso deve ser avaliado individualmente.</p></div>
''',
refs=[('Becker CM et al. ESHRE guideline: endometriosis. Hum Reprod Open. 2022','https://doi.org/10.1093/hropen/hoac009'),
      ('Younis JS et al. Endometrioma surgery: a systematic review and meta-analysis of the effect on antral follicle count and anti-Müllerian hormone. Am J Obstet Gynecol. 2022','https://doi.org/10.1016/j.ajog.2021.06.102'),
      ('Adamson GD, Pasta DJ. Endometriosis fertility index: the new, validated endometriosis staging system. Fertil Steril. 2010','https://doi.org/10.1016/j.fertnstert.2009.09.035'),
      ('Vercellini P et al. Association of endometriosis and adenomyosis with pregnancy and infertility. Fertil Steril. 2023','https://doi.org/10.1016/j.fertnstert.2023.03.018')],
related=['endometriose-profunda-diagnostico','ultrassom-com-preparo-intestinal']
),
dict(
slug='colica-menstrual-forte-e-normal',
title='Cólica menstrual forte é normal? Quando investigar endometriose',
cat='Endometriose', date='2026-11-25',
desc='Cólica que tira você da rotina não deve ser considerada normal. Entenda a diferença entre a cólica comum e a que merece investigação para endometriose.',
body='''
<p class="lead">Muitas mulheres crescem ouvindo que sentir cólica forte “faz parte”. A cólica leve, que melhora com um analgésico comum e não atrapalha a rotina, é de fato frequente. Mas a dor que faz faltar à escola ou ao trabalho, que exige remédios cada vez mais fortes ou que piora com os anos merece ser investigada.</p>
<h2>Cólica comum ou sinal de alerta?</h2>
<p>A chamada cólica primária costuma começar nos primeiros anos após a primeira menstruação, dura um ou dois dias e responde bem a anti-inflamatórios. Já a cólica secundária está ligada a alguma condição do útero ou da pelve, como a endometriose, a adenomiose ou os miomas, e tende a ter um comportamento diferente: é mais intensa, dura mais e muitas vezes vem acompanhada de outros sintomas.</p>
<h2>Sinais que merecem avaliação</h2>
<ul>
<li>Cólica que limita as atividades do dia a dia ou não melhora com analgésicos comuns</li>
<li>Dor que piora a cada ano ou que começa dias antes da menstruação</li>
<li>Dor durante ou após a relação sexual, principalmente na penetração profunda</li>
<li>Dor ou alteração ao evacuar ou urinar durante a menstruação</li>
<li>Dor pélvica também fora do período menstrual</li>
<li>Dificuldade para engravidar</li>
</ul>
<p>Nenhum desses sinais, isoladamente, confirma a endometriose: eles podem ter outras causas. Mas indicam que vale a pena conversar com um ginecologista e investigar.</p>
<h2>Por que o diagnóstico costuma demorar?</h2>
<p>A endometriose afeta cerca de 10% das mulheres em idade reprodutiva, segundo a Organização Mundial da Saúde, e ainda assim o diagnóstico frequentemente leva anos. Parte dessa demora vem da ideia de que a dor menstrual intensa é normal, tanto por parte das pacientes quanto, às vezes, dos próprios serviços de saúde. Outra parte vem de sintomas que se confundem com problemas intestinais ou urinários.</p>
<p>Reconhecer que a dor não é normal é o primeiro passo. Quanto antes a avaliação começa, mais cedo é possível controlar os sintomas e planejar o tratamento.</p>
<h2>Como é feita a investigação</h2>
<p>A consulta começa por uma conversa detalhada sobre a dor: quando começou, como se comporta ao longo do ciclo, o que melhora e o que piora. O exame físico ajuda a identificar pontos dolorosos e nódulos. Em seguida, exames de imagem realizados com protocolo específico, como a ultrassonografia transvaginal com preparo intestinal ou a ressonância magnética, permitem mapear a doença.</p>
<p>A diretriz europeia de endometriose (ESHRE, 2022) reconhece que os exames de imagem têm papel central no diagnóstico e que, em muitos casos, não é preciso fazer uma cirurgia para confirmar a doença e iniciar o tratamento.</p>
<h2>Uma dica prática: anote seus sintomas</h2>
<p>Antes da consulta, registre por dois ou três ciclos a intensidade da dor (de 0 a 10), os dias em que ela aparece, os remédios que você usou e se houve dor ao evacuar, urinar ou na relação sexual. Essas informações ajudam muito na avaliação.</p>
<div class="callout"><strong>Quando procurar atendimento imediato</strong><p>Dor pélvica súbita e muito intensa, especialmente com febre, desmaio, vômitos persistentes ou sangramento muito volumoso, deve ser avaliada em um pronto-atendimento.</p></div>
''',
refs=[('Organização Mundial da Saúde — Endometriosis (fact sheet)','https://www.who.int/news-room/fact-sheets/detail/endometriosis'),
      ('Becker CM et al. ESHRE guideline: endometriosis. Hum Reprod Open. 2022','https://doi.org/10.1093/hropen/hoac009')],
related=['endometriose-profunda-diagnostico','ultrassom-com-preparo-intestinal']
),
dict(
slug='endometriose-profunda-diagnostico',
title='Endometriose profunda: o que é e como é feito o diagnóstico',
cat='Endometriose', date='2026-11-25',
desc='Entenda o que é a endometriose profunda, quais sintomas ela pode causar e por que o mapeamento por imagem é essencial para planejar o tratamento.',
body='''
<p class="lead">A endometriose profunda é a forma em que as lesões infiltram os tecidos abaixo da superfície da pelve, podendo envolver ligamentos, intestino, bexiga e ureteres. Ela costuma estar associada a dor mais intensa e exige uma avaliação cuidadosa antes de qualquer decisão de tratamento.</p>
<h2>O que diferencia a endometriose profunda</h2>
<p>Na endometriose, um tecido semelhante ao endométrio (o revestimento interno do útero) cresce fora do útero e provoca inflamação. Nas formas superficiais, as lesões ficam na camada que reveste a pelve. Na endometriose profunda, elas penetram mais de 5 milímetros abaixo dessa superfície e formam nódulos que podem acometer estruturas como:</p>
<ul>
<li>Ligamentos uterossacros e a região atrás do colo do útero</li>
<li>Septo retovaginal e vagina</li>
<li>Intestino, principalmente o reto e o sigmoide</li>
<li>Bexiga e ureteres</li>
</ul>
<h2>Sintomas mais comuns</h2>
<p>Os sintomas variam conforme a localização das lesões. Além da cólica menstrual intensa, são frequentes a dor profunda na relação sexual, a dor para evacuar durante a menstruação, alterações do hábito intestinal no período menstrual e, quando há acometimento da bexiga, dor ou desconforto para urinar. A dor pélvica crônica e a dificuldade para engravidar também podem estar presentes.</p>
<p>Vale lembrar: a intensidade da dor nem sempre corresponde à extensão da doença. Algumas mulheres com lesões extensas têm poucos sintomas, e o contrário também acontece.</p>
<h2>Como é feito o diagnóstico</h2>
<p>O diagnóstico combina três elementos: a história clínica, o exame físico e os exames de imagem. A diretriz da ESHRE de 2022 passou a valorizar os exames de imagem como ferramenta diagnóstica, deixando de considerar a cirurgia como etapa obrigatória para confirmar a doença.</p>
<p>Os dois principais exames são:</p>
<ul>
<li><strong>Ultrassonografia transvaginal com preparo intestinal:</strong> permite avaliar o útero, os ovários, os ligamentos e a parede do intestino, identificando nódulos e sua profundidade.</li>
<li><strong>Ressonância magnética da pelve com protocolo para endometriose:</strong> oferece uma visão ampla da pelve e é útil em situações específicas, como lesões em locais de difícil acesso ao ultrassom.</li>
</ul>
<p>Em ambos os casos, a experiência de quem realiza e interpreta o exame faz grande diferença. Por isso, existem protocolos internacionais, como o consenso IDEA, que padronizam a forma de examinar e descrever a endometriose no ultrassom.</p>
<h2>Por que o mapeamento é tão importante</h2>
<p>Conhecer a localização, o tamanho e a profundidade de cada lesão é o que permite escolher o melhor caminho. Muitas mulheres têm os sintomas bem controlados com tratamento clínico. Quando a cirurgia é indicada, o mapeamento orienta o planejamento: quais estruturas serão abordadas, se há necessidade de outras especialidades na equipe, como a coloproctologia e a urologia, e qual técnica é mais adequada.</p>
<h2>E o tratamento?</h2>
<p>O tratamento é individualizado e considera os sintomas, os achados dos exames, os tratamentos anteriores e o desejo de gestação. As opções incluem medicamentos hormonais, controle da dor e, em situações selecionadas, a cirurgia por laparoscopia ou robótica. Saiba mais na página sobre <a href="../endometriose.html">endometriose</a> e sobre <a href="../cirurgia-minimamente-invasiva.html">cirurgia minimamente invasiva</a>.</p>
''',
refs=[('Becker CM et al. ESHRE guideline: endometriosis. Hum Reprod Open. 2022','https://doi.org/10.1093/hropen/hoac009'),
      ('Guerriero S et al. Consenso IDEA sobre avaliação ultrassonográfica da endometriose. Ultrasound Obstet Gynecol. 2016','https://doi.org/10.1002/uog.15955'),
      ('Organização Mundial da Saúde — Endometriosis (fact sheet)','https://www.who.int/news-room/fact-sheets/detail/endometriosis')],
related=['ultrassom-com-preparo-intestinal','colica-menstrual-forte-e-normal']
),
dict(
slug='ultrassom-com-preparo-intestinal',
title='Ultrassom com preparo intestinal: para que serve e como se preparar',
cat='Exames', date='2026-11-25',
desc='O ultrassom transvaginal com preparo intestinal é um dos principais exames para mapear a endometriose. Veja para que serve, como é o preparo e o que esperar.',
body='''
<p class="lead">A ultrassonografia transvaginal com preparo intestinal é um dos exames mais importantes na investigação da endometriose. Feita com técnica adequada, ela permite identificar e mapear lesões no útero, nos ovários, nos ligamentos e no intestino, informações essenciais para planejar o tratamento.</p>
<h2>Por que o preparo intestinal faz diferença</h2>
<p>O reto e o sigmoide ficam muito próximos do útero e são locais frequentes de endometriose profunda. Quando o intestino está com fezes e gases, a parede intestinal fica mais difícil de avaliar. O preparo esvazia essa região e melhora a visualização.</p>
<p>Estudos mostram esse benefício na prática. Em um estudo brasileiro com 194 pacientes, o ultrassom com preparo intestinal identificou nódulos no reto e no sigmoide com sensibilidade de 97%, quando comparado aos achados da cirurgia. Em um estudo espanhol que comparou o mesmo exame com e sem preparo nas mesmas pacientes, a sensibilidade para detectar nódulos intestinais passou de 73% sem preparo para 100% com preparo.</p>
<h2>Quando o exame é indicado</h2>
<p>O exame é indicado quando há suspeita de endometriose, especialmente na presença de cólica intensa, dor na relação sexual, dor para evacuar durante a menstruação ou dificuldade para engravidar. Também é usado no acompanhamento de quem já tem o diagnóstico e no planejamento de uma eventual cirurgia.</p>
<h2>Como é o preparo</h2>
<p>O preparo varia de acordo com o serviço que realiza o exame, e é fundamental seguir exatamente as orientações recebidas no agendamento. Em geral, ele inclui:</p>
<ul>
<li>Dieta com poucos resíduos (pobre em fibras) nos dias anteriores</li>
<li>Uso de laxante e/ou lavagem intestinal (enema) antes do exame, conforme a orientação</li>
<li>Em alguns serviços, medicação para reduzir gases</li>
</ul>
<p>Avise o serviço e seu médico se você tiver doenças intestinais, alergias, problemas renais ou cardíacos, ou se estiver grávida. Um estudo que avaliou a tolerância ao preparo mostrou que ele é, de modo geral, bem aceito pelas pacientes.</p>
<h2>Como é o exame</h2>
<p>O exame é feito por via transvaginal, como um ultrassom ginecológico comum, mas costuma ser mais demorado, porque o examinador avalia de forma sistemática cada região da pelve. Pode haver algum desconforto quando o transdutor passa por áreas com lesões; se isso acontecer, avise o examinador.</p>
<p>A experiência de quem realiza o exame é decisiva. Procure serviços e profissionais com experiência específica em endometriose, que sigam protocolos padronizados, como o consenso internacional IDEA.</p>
<h2>Ultrassom ou ressonância?</h2>
<p>Os dois exames são complementares. O ultrassom com preparo intestinal costuma ser o exame inicial na avaliação da endometriose profunda, especialmente para o intestino. A ressonância magnética pode ser indicada para complementar a avaliação ou em situações específicas. A escolha é feita em conjunto com o seu médico.</p>
<h2>Depois do exame</h2>
<p>Leve o laudo e as imagens para a consulta. O resultado do exame, junto com seus sintomas e seus planos, é o que orienta a decisão sobre o tratamento.</p>
''',
refs=[('Gonçalves MO et al. Transvaginal ultrasonography with bowel preparation… Hum Reprod. 2010','https://doi.org/10.1093/humrep/dep433'),
      ('Ros C et al. Bowel preparation improves the accuracy of transvaginal ultrasound… J Minim Invasive Gynecol. 2017','https://doi.org/10.1016/j.jmig.2017.06.024'),
      ('Ros C et al. Bowel preparation prior to transvaginal ultrasound… is well tolerated. Ultrasound Obstet Gynecol. 2021','https://doi.org/10.1002/uog.22058'),
      ('Guerriero S et al. Consenso IDEA. Ultrasound Obstet Gynecol. 2016','https://doi.org/10.1002/uog.15955')],
related=['endometriose-profunda-diagnostico','colica-menstrual-forte-e-normal']
),
]
