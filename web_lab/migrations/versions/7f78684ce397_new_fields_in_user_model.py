"""new fields in user model

Revision ID: 7f78684ce397
Revises: cd9880accd85
Create Date: 2024-12-03 14:00:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '7f78684ce397'
down_revision = 'cd9880accd85' # Loglardan aldığımız önceki sürüm ID'si
branch_labels = None
depends_on = None


def upgrade():
    # HATA ÇÖZÜMÜ: server_default="" eklendi.
    # Bu sayede eski yorumların içeriği boş metin olarak ayarlanacak.
    with op.batch_alter_table('comment', schema=None) as batch_op:
        batch_op.add_column(sa.Column('content', sa.String(length=300), nullable=False, server_default=""))


def downgrade():
    with op.batch_alter_table('comment', schema=None) as batch_op:
        batch_op.drop_column('content')