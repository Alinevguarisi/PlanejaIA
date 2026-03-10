"""Initial: cenarios e simulacoes

Revision ID: 001
Revises:
Create Date: 2025-02-23

"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = "001"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "cenarios",
        sa.Column("id", postgresql.UUID(as_uuid=False), nullable=False),
        sa.Column("nome", sa.String(200), nullable=False),
        sa.Column("salario_mensal", sa.Numeric(15, 2), nullable=False),
        sa.Column("gastos_fixos_mensais", sa.Numeric(15, 2), nullable=False),
        sa.Column("valor_investir", sa.Numeric(15, 2), nullable=False),
        sa.Column("perfil_risco", sa.String(20), nullable=False),
        sa.Column("payload_entrada", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("idx_cenarios_created", "cenarios", ["created_at"], unique=False)

    op.create_table(
        "simulacoes",
        sa.Column("id", postgresql.UUID(as_uuid=False), nullable=False),
        sa.Column("cenario_id", postgresql.UUID(as_uuid=False), nullable=False),
        sa.Column("estrategia_recomendada", sa.String(20), nullable=False),
        sa.Column("resumo", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("amortizacao_json", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("projecao_5_10_20", postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column("explicacao_texto", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=True),
        sa.PrimaryKeyConstraint("id"),
        sa.ForeignKeyConstraint(["cenario_id"], ["cenarios.id"], ondelete="CASCADE"),
    )
    op.create_index("idx_simulacoes_cenario", "simulacoes", ["cenario_id"], unique=False)


def downgrade() -> None:
    op.drop_index("idx_simulacoes_cenario", table_name="simulacoes")
    op.drop_table("simulacoes")
    op.drop_index("idx_cenarios_created", table_name="cenarios")
    op.drop_table("cenarios")
