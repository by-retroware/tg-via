import json
from base_plugin import BasePlugin, HookResult, HookStrategy

__id__ = "via_probe"
__name__ = "Via Probe"
__description__ = "Записывает параметры отправки, ничего не меняет"
__author__ = "probe"
__version__ = "0.0.1"

class ViaProbe(BasePlugin):
    def on_plugin_load(self):
        pass

    def on_send_message_hook(self, account, params):
        try:
            dump = {"type": str(type(params))}
            for name in dir(params):
                if not name.startswith("_"):
                    try:
                        dump[name] = str(getattr(params, name))[:300]
                    except Exception as e:
                        dump[name] = "error: " + str(e)
            with open("/data/data/com.exteragram.messenger/files/via_probe.json", "w") as f:
                json.dump(dump, f, ensure_ascii=False, indent=2)
        except Exception:
            pass
        return HookResult(strategy=HookStrategy.DEFAULT, params=params)
