
def register_action_handlers(fop,higher,lower,management):

    fop.register_action_handler(
        "positive_confirm",
        higher.positive_confirm
    )
    fop.register_action_handler(
        "accept_FDU",
        higher.accept_FDU
    )
    fop.register_action_handler(
        "transmit_AD", 
        lower.transmit_AD
    )
    fop.register_action_handler(
        "directive_confirm",
        management.confirm
    )

    fop.register_action_handler(
        "management_alert",
        management.alert
    )

    fop.register_action_handler(
        "transmit_BD",
        lower.transmit_BD
    )

    fop.register_action_handler(
        "negative_confirm", higher.negative_confirm
    )

    fop.register_action_handler(
        "reject_FDU", higher.reject_FDU
    )

    fop.register_action_handler(
        "directive_reject",
        management.reject
    )
    fop.register_action_handler("transmit_BC", lower.transmit_BC)

    fop.register_action_handler("abort", lower.abort)