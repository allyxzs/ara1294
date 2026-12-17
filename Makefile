.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src bin/ara1294 && ./bin/ara1294 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1294 demo
grafico:
	./bin/ara1294 grafico assets/grafico.svg
serve:
	./bin/ara1294 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1294 grafico .grafico-check.svg
	diff assets/grafico.svg .grafico-check.svg; rm -f .grafico-check.svg
	./bin/ara1294 demo > /dev/null
	./bin/ara1294 simulate exemplo/cenarios.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
	rm -f .grafico-check.svg
