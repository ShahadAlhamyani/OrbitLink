class FOPDispatcherMixin:

    def register_action_handler(self, action_name, handler):
        self.action_handlers[action_name] = handler

    def dispatch_actions(self, actions):

        # FOP-1 → Higher or Lower or Management only | and this method called Callback
        for action_name, payload in actions: # Unpack Tuple

            # Retrieve registered callback
            handler = self.action_handlers.get(action_name)

            if handler is None:
                raise RuntimeError(
                    f"No handler registered for: {action_name}"
                )

            # Invoke callback with payload
            handler(payload) # Ex. management.confirm({"directive": "set_vs","result": "positive"})