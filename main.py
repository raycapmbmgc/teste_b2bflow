from app.services.supabase_service import get_contacts
from app.services.zapi_service import send_message

from app.utils.logger import logger

from config import MAX_CONTACTS


def main():

    logger.info("Iniciando aplicação")

    try:

        contacts = get_contacts(MAX_CONTACTS)

        if not contacts:
            logger.warning(
                "Nenhum contato encontrado."
            )
            return

        for contact in contacts:

            try:

                name = contact["nome"]
                phone = contact["telefone"]

                send_message(
                    phone,
                    name
                )

                logger.info(
                    f"Mensagem enviada para {name}"
                )

                print(
                    f"Mensagem enviada para {name}"
                )

            except Exception as error:

                logger.error(
                    f"Erro ao enviar para "
                    f"{contact.get('nome')}: {error}"
                )

                print(
                    f"Erro ao enviar para "
                    f"{contact.get('nome')}"
                )

    except Exception as error:

        logger.critical(
            f"Erro geral: {error}"
        )

        import traceback

        print("Erro ao executar aplicação:")
        traceback.print_exc()


if __name__ == "__main__":
    main()