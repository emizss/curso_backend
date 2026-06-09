
-- Table: public.produto

-- DROP TABLE IF EXISTS public.produto;

CREATE TABLE IF NOT EXISTS public.produto
(
    id bigint NOT NULL DEFAULT nextval('produto_id_seq'::regclass),
    nome character varying COLLATE pg_catalog."default",
    valor numeric(10,2),
    data_cadastro character varying COLLATE pg_catalog."default",
    CONSTRAINT produto_pkey PRIMARY KEY (id)
)

TABLESPACE pg_default;

ALTER TABLE IF EXISTS public.produto
    OWNER to postgres;