select p.nome_produto, m.nome_marca from produtos p
left join marca m on p.marca_id = m.id;

select p.nome_produto, m.nome_marca from produtos p
left join marca m on p.marca_id = m.id
where p.preco_produto < 200;

select  m.nome_marca, p.nome_produto from marca m left join produtos p  on  m.id = p.marca_id;

select  m.nome_marca, p.nome_produto from marca m right join produtos p  on  m.id = p.marca_id;

--apesar das tabelas terem o mesmo resultado, a tabela dominante no left é marca e no right é produtos