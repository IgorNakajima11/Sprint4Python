import argparse
from datetime import date

from sqlalchemy import text

from app.db.mongo import get_logs_collection
from app.db.mysql import create_all_tables, engine
from app.services.apolices import cancelar_apolice, emitir_apolice
from app.services.clientes import criar_cliente
from app.services.seguros import criar_seguro
from app.services.sinistros import abrir_sinistro, fechar_sinistro


def cmd_init_db(_args):
    create_all_tables()
    print("✅ Tabelas MySQL criadas/atualizadas (create_all).")


def cmd_ping(_args):
    with engine.connect() as conn:
        conn.execute(text("SELECT 1"))
    col = get_logs_collection()
    col.estimated_document_count()
    print("✅ Conexões OK (MySQL + Mongo).")


def cmd_add_cliente(args):
    novo_id = criar_cliente(args.nome, args.documento, args.email)
    print(f"✅ Cliente criado com id={novo_id} e log registrado no Mongo.")


def cmd_add_seguro(args):
    seguro_id = criar_seguro(args.nome, args.cobertura, args.premio_base)
    print(f"✅ Seguro criado id={seguro_id}")


def cmd_emitir_apolice(args):
    apolice_id = emitir_apolice(
        cliente_id=args.cliente_id,
        seguro_id=args.seguro_id,
        premio_total=args.premio_total,
        vigencia_inicio=date.fromisoformat(args.vigencia_inicio),
        vigencia_fim=date.fromisoformat(args.vigencia_fim),
    )
    print(f"✅ Apólice emitida id={apolice_id}")


def cmd_cancelar_apolice(args):
    cancelar_apolice(args.apolice_id)
    print(f"✅ Apólice cancelada id={args.apolice_id}")


def cmd_abrir_sinistro(args):
    sinistro_id = abrir_sinistro(
        apolice_id=args.apolice_id,
        descricao=args.descricao,
        valor_estimado=args.valor_estimado,
    )
    print(f"✅ Sinistro aberto id={sinistro_id}")


def cmd_fechar_sinistro(args):
    fechar_sinistro(args.sinistro_id)
    print(f"✅ Sinistro fechado id={args.sinistro_id}")


def build_parser():
    p = argparse.ArgumentParser(prog="seguradora")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp_init = sub.add_parser("init-db", help="Cria as tabelas no MySQL")
    sp_init.set_defaults(func=cmd_init_db)

    sp_ping = sub.add_parser("ping", help="Testa conexões com MySQL e Mongo")
    sp_ping.set_defaults(func=cmd_ping)

    sp_add = sub.add_parser("add-cliente", help="Cria um cliente de teste")
    sp_add.add_argument("--nome", required=True)
    sp_add.add_argument("--documento", required=True)
    sp_add.add_argument("--email", required=True)
    sp_add.set_defaults(func=cmd_add_cliente)

    sp_add_seguro = sub.add_parser("add-seguro", help="Cria um seguro")
    sp_add_seguro.add_argument("--nome", required=True)
    sp_add_seguro.add_argument("--cobertura", required=True)
    sp_add_seguro.add_argument("--premio_base", type=float, required=True)
    sp_add_seguro.set_defaults(func=cmd_add_seguro)

    sp_emitir = sub.add_parser("emitir-apolice", help="Emite uma apólice")
    sp_emitir.add_argument("--cliente_id", type=int, required=True)
    sp_emitir.add_argument("--seguro_id", type=int, required=True)
    sp_emitir.add_argument("--premio_total", type=float, required=True)
    sp_emitir.add_argument("--vigencia_inicio", required=True, help="Data ISO: YYYY-MM-DD")
    sp_emitir.add_argument("--vigencia_fim", required=True, help="Data ISO: YYYY-MM-DD")
    sp_emitir.set_defaults(func=cmd_emitir_apolice)

    sp_cancelar = sub.add_parser("cancelar-apolice", help="Cancela uma apólice")
    sp_cancelar.add_argument("--apolice_id", type=int, required=True)
    sp_cancelar.set_defaults(func=cmd_cancelar_apolice)

    sp_abrir = sub.add_parser("abrir-sinistro", help="Abre um sinistro")
    sp_abrir.add_argument("--apolice_id", type=int, required=True)
    sp_abrir.add_argument("--descricao", required=True)
    sp_abrir.add_argument("--valor_estimado", type=float, required=True)
    sp_abrir.set_defaults(func=cmd_abrir_sinistro)

    sp_fechar = sub.add_parser("fechar-sinistro", help="Fecha um sinistro")
    sp_fechar.add_argument("--sinistro_id", type=int, required=True)
    sp_fechar.set_defaults(func=cmd_fechar_sinistro)

    return p


def main():
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
