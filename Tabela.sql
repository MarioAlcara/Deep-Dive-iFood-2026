CREATE TABLE analise_ifood (
    id_pedido SERIAL PRIMARY KEY,
    data_pedido DATE,
    categoria_comida VARCHAR(50), -- Ex: Pizza, Burguer, Japonesa
    valor_pedido DECIMAL(10,2),
    tempo_entrega_minutos INT,
    status_pedido VARCHAR(20), -- Ex: Concluído, Cancelado
    unidade_atendimento VARCHAR(50) -- Ex: Santo André, São Paulo, SBC
);