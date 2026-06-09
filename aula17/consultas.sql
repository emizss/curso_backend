---atividade 17---

select p.nome_produto, m.nome_marca from produtos p 
inner join marca m on p.marca_id = m.id;

select p.nome_produto, p.preco_produto, m.pais_origem from produtos p
inner join marca m on p.marca_id = m.id;

select p.nome_produto, m.nome_marca from produtos p
inner join marca m on p.marca_id = m.id
where p.preco_produto > 500.0;

SELECT m.nome_marca, p.nome_produto, p.preco_produto FROM produtos p
INNER JOIN marca m ON p.marca_id = m.id
ORDER BY m.nome_marca ASC, p.preco_produto desc;

select p.nome_produto, p.preco_produto from produtos p 
inner join marca m on p.marca_id = m.id
where m.pais_origem = 'Brasil';

select p.nome_produto, m.nome_marca, p.estoque from produtos p 
inner join marca m on p.marca_id = m.id
where m.nome_marca = 'TechWave' or m.nome_marca = 'StyleWear';

select p.nome_produto, m.nome_marca from produtos p 
inner join marca m on p.marca_id = m.id
order by p.preco_produto desc limit 1;



