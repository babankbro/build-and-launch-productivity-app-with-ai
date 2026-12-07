"""All pages of the learner manual, in order."""
import importlib


def build_pages(b):
    P = []
    for name in ("pages_intro", "pages_e1", "pages_e2", "pages_e3", "pages_end"):
        try:
            mod = importlib.import_module(name)
        except ModuleNotFoundError:
            print("skip", name)
            continue
        try:
            P += mod.pages(b)
        except (FileNotFoundError, StopIteration) as e:
            print('NOT READY', name, str(e)[-90:])
    return P
