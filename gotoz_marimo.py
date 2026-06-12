import marimo

__generated_with = "0.10.13"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _():
    from pycromanager import Bridge

    #Create the Micro-Managert to Pycro-Manager transfer layer
    bridge = Bridge()
    #get object representing micro-manager core
    core = bridge.get_core()
    return Bridge, bridge, core


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
