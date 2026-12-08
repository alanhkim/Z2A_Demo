"""Optional debug-mode example. Run only on a trusted local machine."""

from app import app


def run_debug_lab():
    # WARNING CWE-489: debug=True enables Flask's interactive debugger as a dangerous sink.
    # There is no request source here: this unsafe configuration affects incoming requests.
    app.run(host="127.0.0.1", port=5057, debug=True, use_reloader=False)


if __name__ == "__main__":
    run_debug_lab()
