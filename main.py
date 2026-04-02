from di.container import Container


container = Container()
app = container.create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
