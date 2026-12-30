from functions.InfoDynamics import InfoDynamics
import numpy as np

def extract_novelty_resonance(df, theta, dates, window):
    idmdl = InfoDynamics(data = theta, time = dates, window = window)
    idmdl.novelty()
    idmdl.transience()
    idmdl.resonance()

    df["novelty"] = idmdl.nsignal
    df["transience"] = idmdl.tsignal
    df["resonance"] = idmdl.rsignal
    df["nsigma"] = idmdl.nsigma
    df["tsigma"] = idmdl.tsigma
    df["rsigma"] = idmdl.rsigma
    return df